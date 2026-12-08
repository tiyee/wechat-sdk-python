import base64
import hashlib
import inspect
import json
import re
import time
from email import policy
from email.parser import BytesParser
from pathlib import Path
from urllib.parse import quote

import httpx
import pytest
from account_contracts import bind_route, response_data
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from pydantic import ValidationError

from wechat_sdk_python.core import WeChatTransportError
from wechat_sdk_python.pay import PayAPIError, PayClient
from wechat_sdk_python.pay.api.bill import BillAPI
from wechat_sdk_python.pay.api.certificates import CertificatesAPI
from wechat_sdk_python.pay.api.fund_app import FundAppAPI
from wechat_sdk_python.pay.api.marketing import MarketingAPI
from wechat_sdk_python.pay.api.merchant_service import MerchantServiceAPI
from wechat_sdk_python.pay.api.offline_face_mch import OfflineFaceMchAPI
from wechat_sdk_python.pay.api.partner.transactions import PartnerTransactionsAPI
from wechat_sdk_python.pay.api.partner.transactions.app import AppAPI
from wechat_sdk_python.pay.api.partner.transactions.h5 import H5API
from wechat_sdk_python.pay.api.partner.transactions.jsapi import JsapiAPI
from wechat_sdk_python.pay.api.partner.transactions.native import NativeAPI
from wechat_sdk_python.pay.api.partner.transactions.order import OrderAPI
from wechat_sdk_python.pay.api.pay_score import PayScoreAPI
from wechat_sdk_python.pay.api.profit_sharing import ProfitSharingAPI
from wechat_sdk_python.pay.api.refund import RefundAPI
from wechat_sdk_python.pay.api.transactions import TransactionsAPI
from wechat_sdk_python.pay.exceptions import PayNetworkError, PaySystemError
from wechat_sdk_python.pay.models.certificates import GetCertificatesData
from wechat_sdk_python.pay.models.smart_guide.guides import UpdateGuideRequest
from wechat_sdk_python.pay.notifications import Notifications
from wechat_sdk_python.pay.sign import (
    MerchantCredential,
    PayCryptoError,
    PlatformCredential,
)

ROUTES = [
    json.loads(line)
    for line in (Path(__file__).parent / "fixtures/pay_routes.jsonl")
    .read_text()
    .splitlines()
]
API_KEY = b"a" * 32


@pytest.fixture(scope="module", name="credentials")
def credentials_fixture():
    def key():
        return rsa.generate_private_key(public_exponent=65537, key_size=2048)

    return MerchantCredential("123", "A1", key()), key()


def signed(body, private, status=200, timestamp=None):
    stamp = str(timestamp if timestamp is not None else int(time.time()))
    signature = private.sign(
        stamp.encode() + b"\nnonce\n" + body + b"\n",
        padding.PKCS1v15(),
        hashes.SHA256(),
    )
    return httpx.Response(
        status,
        content=body,
        headers={
            "Wechatpay-Serial": "B1",
            "Wechatpay-Nonce": "nonce",
            "Wechatpay-Timestamp": stamp,
            "Wechatpay-Signature": base64.b64encode(signature).decode(),
        },
    )


def make_client(credentials, http, *, app_id="wx"):
    merchant, key = credentials
    return PayClient(
        merchant=merchant,
        platforms=[PlatformCredential("B1", key.public_key())],
        app_id=app_id,
        api_v3_key=API_KEY,
        http_client=http,
    )


@pytest.mark.parametrize(
    "channel,resource",
    [("app", AppAPI), ("h5", H5API), ("jsapi", JsapiAPI), ("native", NativeAPI)],
)
def test_partner_prepay_resource_imports(credentials, channel, resource):
    from wechat_sdk_python.pay.api.partner_transactions import (
        PartnerTransactionsAPI as LegacyPartnerTransactionsAPI,
    )

    assert LegacyPartnerTransactionsAPI is PartnerTransactionsAPI
    with httpx.Client() as http:
        client = make_client(credentials, http)
        direct = resource(client)
        grouped = getattr(PartnerTransactionsAPI(client), channel)
        assert grouped.prepay.__func__ is direct.prepay.__func__
        assert grouped.client is direct.client is client


@pytest.mark.parametrize("offset", [-301, -300, 0, 300, 301])
def test_signed_order_lookup_uses_fresh_response(credentials, monkeypatch, offset):
    now = 1_800_000_000
    monkeypatch.setattr(time, "time", lambda: now)
    data = {
        "appid": "wx",
        "mchid": "123",
        "out_trade_no": "order001",
        "trade_state": "NOTPAY",
        "trade_state_desc": "未支付",
        "scene_info": {"payer_client_ip": "127.0.0.1"},
    }
    response = signed(json.dumps(data).encode(), credentials[1], timestamp=now + offset)
    with httpx.Client(transport=httpx.MockTransport(lambda _: response)) as http:
        client = make_client(credentials, http)
        if abs(offset) <= 300:
            order = TransactionsAPI(client).get_order(out_trade_no="order001")
            assert order.scene_info.device_id is None
            assert order.model_dump(exclude_unset=True) == data
        else:
            with pytest.raises(PayCryptoError, match="five-minute"):
                TransactionsAPI(client).get_order(out_trade_no="order001")


@pytest.mark.parametrize("partner", [False, True])
def test_transaction_id_query_requires_device_id_when_scene_is_present(
    credentials, partner
):
    payload = {
        "out_trade_no": "order001",
        "trade_state": "SUCCESS",
        "trade_state_desc": "已支付",
        "scene_info": {},
    }
    if partner:
        payload.update(sp_appid="wx", sp_mchid="123", sub_mchid="456")
    else:
        payload.update(appid="wx", mchid="123")
    response = signed(json.dumps(payload).encode(), credentials[1])
    with httpx.Client(transport=httpx.MockTransport(lambda _: response)) as http:
        client = make_client(credentials, http)
        with pytest.raises(ValidationError, match="device_id"):
            if partner:
                PartnerTransactionsAPI(client).get_order(
                    sub_mch_id="456", transaction_id="wx-id"
                )
            else:
                TransactionsAPI(client).get_order(transaction_id="wx-id")


def verify_request(request, merchant, signed_body):
    attrs = dict(re.findall(r'(\w+)="([^"]+)"', request.headers["Authorization"]))
    assert attrs["mchid"] == merchant.mchid and attrs["serial_no"] == merchant.serial
    message = b"\n".join(
        [
            request.method.encode(),
            request.url.raw_path,
            attrs["timestamp"].encode(),
            attrs["nonce_str"].encode(),
            signed_body,
            b"",
        ]
    )
    merchant.private_key.public_key().verify(
        base64.b64decode(attrs["signature"]),
        message,
        padding.PKCS1v15(),
        hashes.SHA256(),
    )


def decrypt_field(ciphertext, private):
    pad = padding.OAEP(
        mgf=padding.MGF1(hashes.SHA1()), algorithm=hashes.SHA1(), label=None
    )
    return private.decrypt(base64.b64decode(ciphertext), pad).decode()


@pytest.mark.parametrize(
    "case", ROUTES, ids=lambda case: case["entry"] + "-" + case["doc"]
)
def test_resource_contract(case, credentials):
    merchant, platform = credentials
    name = case["entry"]
    path = case["path"]
    ids, query, payload = (case.get(k, {}) for k in ("ids", "query", "body"))
    args = {**ids, **query, **payload}
    app_id = next(
        (args.pop(k) for k in ("appid", "combine_appid", "sp_appid") if k in args), None
    )
    mch_id = next(
        (args.pop(k) for k in ("mchid", "combine_mchid", "sp_mchid") if k in args),
        merchant.mchid,
    )
    merchant = MerchantCredential(mch_id, merchant.serial, merchant.private_key)
    expected = case.get("response", {})
    status = 200
    binary = b"mock-file"
    if name.endswith("prepay"):
        if ".native." in name:
            expected = {"code_url": "weixin://wxpay/test"}
        elif ".h5." in name:
            expected = {"h5_url": "https://wx.tenpay.com/test"}
        else:
            expected = {"prepay_id": "prepay-test"}
    if name.endswith("close_order"):
        expected, status = {}, 204
    download = path == "{download_url}"
    upload = name in {
        "merchant_service.images.upload",
        "marketing.favor.media.upload_image",
    }
    flow = name.endswith(("_refund_flow", "_use_flow"))
    if download:
        path = (
            "/v3/billdownload/file"
            if name == "bill.download"
            else "/v3/transferdownload/signfile"
        )
        args = {
            "download_url": "https://api.mch.weixin.qq.com"
            + path
            + "?token=a%2Bb&part=1",
            "hash_type": "SHA256",
            "hash_value": hashlib.sha256(binary).hexdigest(),
        }
        expected = binary
    if upload:
        args.update(filename="sample.png", file=binary)
        expected = (
            {"media_id": "test"}
            if name.endswith(".upload")
            else {"media_url": "https://example.test/image"}
        )
    if flow:
        expected = {
            "url": "https://api.mch.weixin.qq.com/v3/billdownload/file?token=a",
            "hash_type": "SHA1",
            "hash_value": hashlib.sha1(binary).hexdigest(),
        }
    if name.endswith("get_image"):
        expected = binary
    if case.get("headers"):
        args["idempotency_key"] = case["headers"]["Idempotency-Key"]

    def respond(request):
        assert request.method == case["method"]
        assert request.url.host == "api.mch.weixin.qq.com"
        assert request.url.raw_path.split(b"?")[0].decode() == path.format(
            **{k: quote(str(v), safe="") for k, v in ids.items()}
        )
        if download:
            assert request.url.query == b"token=a%2Bb&part=1"
        else:
            actual_query = dict(request.url.params)
            for k, v in query.items():
                if name == "smart_guide.guides.get_guides" and k == "mobile":
                    actual_query[k] = decrypt_field(actual_query[k], platform)
                if isinstance(v, (dict, list)):
                    actual_query[k] = json.loads(actual_query[k])
            assert actual_query == {
                k: (
                    v
                    if isinstance(v, (dict, list))
                    else str(v).lower()
                    if isinstance(v, bool)
                    else str(v)
                )
                for k, v in query.items()
            }
        for k, v in case.get("headers", {}).items():
            assert request.headers[k] == v
        signed_body = request.content
        if upload:
            mime = BytesParser(policy=policy.default).parsebytes(
                b"Content-Type: "
                + request.headers["content-type"].encode()
                + b"\r\n\r\n"
                + request.content
            )
            parts = {
                part.get_param("name", header="content-disposition"): part
                for part in mime.iter_parts()
            }
            signed_body = parts["meta"].get_payload(decode=True)
            assert json.loads(signed_body) == {
                "filename": "sample.png",
                "sha256": hashlib.sha256(binary).hexdigest(),
            }
            assert parts["file"].get_payload(decode=True) == binary
        elif payload:
            data = json.loads(request.content)
            if name == "offline_face.contracts.presign":
                user = data["facepay_user"]
                user["identification_name"] = decrypt_field(
                    user["identification_name"], platform
                )
                identity = user["identification"]
                identity["identification_number"] = decrypt_field(
                    identity["identification_number"], platform
                )
            sensitive = {
                "med_ins.orders.create_order": ("payer.name", "payer.id_digest"),
                "smart_guide.guides.create_guide": ("name", "mobile"),
                "offline_face_mch.organizations.update_user": ("user_name",),
                "smart_guide.guides.update_guide": ("name", "mobile"),
                "profit_sharing.orders.create_order": ("receivers.name",),
            }
            for field in sensitive.get(name, ()):
                assert request.headers["Wechatpay-Serial"] == "B1"
                a, _, b = field.partition(".")
                records = data[a] if b else data
                for record in records if isinstance(records, list) else [records]:
                    if (b or a) in record:
                        record[b or a] = decrypt_field(record[b or a], platform)
            assert data == payload
        else:
            assert not request.content
        verify_request(request, merchant, signed_body)
        body = (
            expected if isinstance(expected, bytes) else json.dumps(expected).encode()
        )
        if download or flow:
            return httpx.Response(200, content=body)
        return signed(b"" if status == 204 else body, platform, status)

    with httpx.Client(transport=httpx.MockTransport(respond)) as http:
        client = make_client((merchant, platform), http, app_id=app_id)
        method = bind_route(client, name)
        doc = inspect.getdoc(method)
        assert doc.splitlines()[1] == "" and doc.splitlines()[2].startswith(
            "该接口用于"
        )
        assert case["method"] + " " + case["path"] in doc
        assert case["doc"] in doc
        result = method(**args)
        if name == "certificates.get_certificates":
            for certificate, raw in zip(result.data, expected["data"]):
                assert certificate.effective_time.isoformat() == raw["effective_time"]
                assert certificate.expire_time.isoformat() == raw["expire_time"]
        assert response_data(result) == expected
        if name in {
            "partner_transactions.get_order",
            "partner_transactions.close_order",
        }:
            method_name = name.rsplit(".", 1)[1]
            args["sub_mch_id"] = args.pop("sub_mchid")
            for orders in (OrderAPI(client), PartnerTransactionsAPI(client).order):
                assert response_data(getattr(orders, method_name)(**args)) == expected


def test_smart_guide_request_preserves_qr_code_wire_name():
    request = UpdateGuideRequest(group_qr_code="https://example.com/group")
    assert request.to_payload() == {"group_qrcode": request.group_qr_code}


@pytest.mark.parametrize("times", [{}, {"effective_time": None, "expire_time": None}])
def test_certificate_times_can_be_absent_or_null(times):
    certificate = GetCertificatesData(
        serial_no="B1",
        encrypt_certificate={
            "algorithm": "AEAD_AES_256_GCM",
            "nonce": "n",
            "ciphertext": "c",
        },
        **times,
    )
    assert certificate.effective_time is None
    assert certificate.expire_time is None


@pytest.mark.parametrize(
    "entry,first,second",
    [
        ("transactions.get_order", "transaction_id", "out_trade_no"),
        ("med_ins.orders.get_order", "out_trade_no", "mix_trade_no"),
        ("pay_score.service_order.get_order", "out_order_no", "query_id"),
        (
            "fund_app.mch_transfer.transfer_bills.get_transfer",
            "out_bill_no",
            "transfer_bill_no",
        ),
        (
            "fund_app.mch_transfer.elec_sign.create_receipt",
            "out_bill_no",
            "transfer_bill_no",
        ),
        (
            "fund_app.mch_transfer.elec_sign.get_receipt",
            "out_bill_no",
            "transfer_bill_no",
        ),
        (
            "offline_face_mch.organizations.get_organizations",
            "organization_name",
            "organization_id",
        ),
    ],
)
def test_exclusive_ids(entry, first, second, credentials):
    with httpx.Client(
        transport=httpx.MockTransport(lambda req: pytest.fail("sent invalid request"))
    ) as http:
        client = make_client(credentials, http)
        method = bind_route(client, entry)
        base = {"service_id": "s"} if entry.startswith("payscore") else {}
        for invalid in (
            {},
            {first: ""},
            {second: "  "},
            {first: "a", second: "b"},
            {first: "", second: "b"},
        ):
            with pytest.raises(ValueError):
                method(**base, **invalid)


def test_native_timeout_then_query_original_order(credentials):
    calls = []

    def respond(req):
        calls.append((req.method, req.url.raw_path))
        if len(calls) == 1:
            raise httpx.ReadTimeout("timeout")
        return signed(
            json.dumps(
                {
                    "appid": "wx",
                    "mchid": "123",
                    "out_trade_no": "A|B",
                    "trade_state": "SUCCESS",
                    "trade_state_desc": "支付成功",
                }
            ).encode(),
            credentials[1],
        )

    with httpx.Client(transport=httpx.MockTransport(respond)) as http:
        client = make_client(credentials, http)
        assert isinstance(RefundAPI(client), RefundAPI)
        with pytest.raises(PayNetworkError, match="ReadTimeout"):
            TransactionsAPI(client).native.prepay(
                description="商品",
                amount={"total": 123},
                out_trade_no="A|B",
                notify_url="https://merchant.example/notify",
            )
        assert (
            TransactionsAPI(client).get_order(out_trade_no="A|B").trade_state
            == "SUCCESS"
        )
    assert calls == [
        ("POST", b"/v3/pay/transactions/native"),
        ("GET", b"/v3/pay/transactions/out-trade-no/A%7CB?mchid=123"),
    ]


def test_signed_error_missing_signature_download_hash_and_host(credentials):
    platform = credentials[1]
    responses = iter(
        [
            httpx.Response(502, text="gateway unavailable"),
            signed(b'{"code":"SYSTEM_ERROR","message":"busy"}', platform, 503),
            signed(b'{"code":"ORDER_NOT_EXIST","message":"missing"}', platform, 404),
            httpx.Response(200, json={}),
            httpx.Response(200, content=b"bad"),
        ]
    )
    with httpx.Client(
        transport=httpx.MockTransport(lambda req: next(responses))
    ) as http:
        client = make_client(credentials, http)
        with pytest.raises(PayNetworkError):
            TransactionsAPI(client).get_order(out_trade_no="missing")
        with pytest.raises(PaySystemError, match="SYSTEM_ERROR"):
            TransactionsAPI(client).get_order(out_trade_no="missing")
        with pytest.raises(PayAPIError) as caught:
            TransactionsAPI(client).get_order(out_trade_no="missing")
        assert caught.value.client is client
        assert caught.value.request is caught.value.response.request
        assert caught.value.response.json()["code"] == caught.value.errcode
        assert (caught.value.status_code, caught.value.code, caught.value.message) == (
            404,
            "ORDER_NOT_EXIST",
            "missing",
        )
        with pytest.raises(PayCryptoError):
            CertificatesAPI(client).get_certificates()
        for url in [
            "http://api.mch.weixin.qq.com/download",
            "https://example.test/file",
            "https://api.mch.weixin.qq.com:444/file",
        ]:
            with pytest.raises(ValueError):
                BillAPI(client).download(
                    download_url=url, hash_type="SHA1", hash_value="00"
                )
        with pytest.raises(PayCryptoError, match="hash mismatch"):
            FundAppAPI(client).mch_transfer.elec_sign.download(
                download_url="https://api.mch.weixin.qq.com/receipt?token=x",
                hash_type="SHA256",
                hash_value="00",
            )


# The same event_type identifies ordinary, combined and parking transactions.
NOTIFICATIONS = [
    (
        "payment",
        "TRANSACTION.SUCCESS",
        "transaction",
        {
            "mchid": "123",
            "out_trade_no": "order1",
            "amount": {"total": 125},
            "trade_state": "SUCCESS",
        },
    ),
    (
        "partner_payment",
        "TRANSACTION.SUCCESS",
        "transaction",
        {
            "sp_mchid": "123",
            "sub_mchid": "456",
            "out_trade_no": "order1",
            "amount": {"total": 125},
            "trade_state": "SUCCESS",
        },
    ),
    (
        "combine",
        "TRANSACTION.SUCCESS",
        "transaction",
        {
            "combine_mchid": "123",
            "combine_out_trade_no": "group1",
            "sub_orders": [
                {
                    "mchid": "124",
                    "out_trade_no": "child1",
                    "amount": {"total_amount": 125},
                    "trade_state": "SUCCESS",
                }
            ],
        },
    ),
    (
        "refund",
        "REFUND.SUCCESS",
        "refund",
        {"mchid": "123", "out_refund_no": "refund1", "refund_status": "SUCCESS"},
    ),
    (
        "refund",
        "REFUND.CLOSED",
        "refund",
        {"mchid": "123", "out_refund_no": "refund1", "refund_status": "CLOSED"},
    ),
    (
        "refund",
        "REFUND.ABNORMAL",
        "refund",
        {"mchid": "123", "out_refund_no": "refund1", "refund_status": "ABNORMAL"},
    ),
    (
        "medical",
        "MEDICAL_INSURANCE.SUCCESS",
        "",
        {"mix_trade_no": "mix1", "appid": "wx", "total_fee": 120},
    ),
    (
        "payscore",
        "PAYSCORE.USER_CONFIRM",
        "payscore",
        {"mchid": "123", "out_order_no": "score1"},
    ),
    (
        "payscore",
        "PAYSCORE.USER_PAID",
        "payscore",
        {"mchid": "123", "out_order_no": "score1"},
    ),
    (
        "parking_entry",
        "TRANSACTION.SUCCESS",
        "transaction",
        {"sp_mchid": "123", "out_parking_no": "park1"},
    ),
    (
        "parking_payment",
        "TRANSACTION.SUCCESS",
        "",
        {"sp_mchid": "123", "out_trade_no": "park-order1", "trade_state": "SUCCESS"},
    ),
    (
        "parking_payment",
        "TRANSACTION.FAIL",
        "",
        {"sp_mchid": "123", "out_trade_no": "park-order1", "trade_state": "PAY_FAIL"},
    ),
    (
        "parking_payment",
        "TRANSACTION.PAY_BACK",
        "",
        {"sp_mchid": "123", "out_trade_no": "park-order1", "user_repaid": "Y"},
    ),
    (
        "profitsharing",
        "TRANSACTION.SUCCESS",
        "profitsharing",
        {
            "mchid": "456",
            "out_order_no": "share1",
            "receiver": {"type": "MERCHANT_ID", "account": "123"},
        },
    ),
    (
        "transfer",
        "MCHTRANSFER.BILL.FINISHED",
        "mch_payment",
        {"mch_id": "123", "out_bill_no": "bill1", "state": "SUCCESS"},
    ),
    (
        "transfer_authorization",
        "MCHTRANSFER.AUTHORIZATION.CONFIRMED",
        "mch_payment",
        {"out_authorization_no": "auth1"},
    ),
    (
        "transfer_authorization",
        "MCHTRANSFER.AUTHORIZATION.CLOSED",
        "mch_payment",
        {"out_authorization_no": "auth1"},
    ),
    (
        "coupon",
        "COUPON.USE",
        "coupon",
        {"stock_creator_mchid": "123", "coupon_id": "coupon1"},
    ),
    (
        "mall_authorization",
        "MALL_AUTH.ACTIVATE_CARD",
        "discount_card",
        {"mchid": "123", "openid": "user1"},
    ),
    (
        "mall_payment",
        "MALL_TRANSACTION.SUCCESS",
        "discount_card",
        {"mchid": "123", "transaction_id": "wx-order"},
    ),
    (
        "mall_refund",
        "MALL_REFUND.SUCCESS",
        "mall_refund",
        {"mchid": "123", "refund_id": "wx-refund"},
    ),
    ("complaint", "COMPLAINT.CREATE", "complaint", {"complaint_id": "complaint1"}),
    (
        "complaint",
        "COMPLAINT.STATE_CHANGE",
        "complaint",
        {"complaint_id": "complaint1"},
    ),
    ("security", "SECURITY_ECHO.SUCCESS", "security", {"echo_message": "echo"}),
]


def notification(platform, event, original, payload, **changes):
    nonce = b"123456789012"
    encrypted = AESGCM(API_KEY).encrypt(
        nonce, json.dumps(payload).encode(), b"test-aad"
    )
    resource = {
        "associated_data": "test-aad",
        "nonce": nonce.decode(),
        "algorithm": "AEAD_AES_256_GCM",
        "ciphertext": base64.b64encode(encrypted).decode(),
        **changes,
    }
    if original:
        resource["original_type"] = original
    body = json.dumps(
        {
            "resource": resource,
            "event_type": event,
            "resource_type": "encrypt-resource",
            "id": "event1",
        }
    ).encode()
    return signed(body, platform)


@pytest.mark.parametrize("scenario,event,original,payload", NOTIFICATIONS)
def test_notification_scenarios(credentials, scenario, event, original, payload):
    with httpx.Client() as http:
        client = make_client(credentials, http)
        message = notification(credentials[1], event, original, payload)
        result = Notifications(client).parse(
            message.headers, message.content, scenario=scenario
        )
        assert result.plaintext == payload
        assert (
            Notifications(client)
            .parse(message.headers, message.content, scenario=scenario)
            .id
            == result.id
        )
        assert Notifications(client).acknowledge().status_code == 204


@pytest.mark.parametrize(
    "receiver",
    [
        None,
        {},
        {"type": "PERSONAL_OPENID", "account": "123"},
        {"type": "MERCHANT_ID", "account": "456"},
    ],
)
def test_profitsharing_rejects_wrong_receiver(credentials, receiver):
    with httpx.Client() as http:
        client = make_client(credentials, http)
        data = {"mchid": "123", "out_order_no": "order", "receiver": receiver}
        message = notification(
            credentials[1], "TRANSACTION.SUCCESS", "profitsharing", data
        )
        with pytest.raises(PayCryptoError):
            Notifications(client).parse(
                message.headers, message.content, scenario="profitsharing"
            )


def test_notification_failures_and_key_rotation(credentials):
    merchant, key = credentials
    with httpx.Client() as http:
        client = PayClient(
            merchant=merchant,
            platforms=[
                PlatformCredential("A0", merchant.private_key.public_key()),
                PlatformCredential("B1", key.public_key()),
            ],
            api_v3_key=API_KEY,
            http_client=http,
        )
        _, event, original, payload = NOTIFICATIONS[0]
        valid = notification(key, event, original, payload)
        bad = [
            notification(key, event, original, {**payload, "mchid": "other"}),
            notification(key, "TRANSACTION.UNKNOWN", original, payload),
            notification(key, event, original, payload, ciphertext="AAAA"),
            notification(key, event, original, payload, algorithm="OTHER"),
            signed(valid.content, key, timestamp=int(time.time()) - 301),
        ]
        for message in bad:
            with pytest.raises(PayCryptoError):
                Notifications(client).parse(
                    message.headers, message.content, scenario="payment"
                )
        with pytest.raises(PayCryptoError):
            Notifications(client).parse(
                valid.headers, valid.content + b" ", scenario="payment"
            )
        with pytest.raises(PayCryptoError):
            Notifications(client).parse(
                valid.headers, valid.content, scenario="combine"
            )


@pytest.mark.parametrize(
    "entry,fields,query_entry,query_fields",
    [
        (
            "fund_app.mch_transfer.transfer_bills.create_transfer",
            {
                "out_bill_no": "bill1",
                "transfer_scene_id": "1000",
                "openid": "user",
                "transfer_amount": 100,
                "transfer_remark": "test",
                "transfer_scene_report_infos": [],
            },
            "fund_app.mch_transfer.transfer_bills.get_transfer",
            {"out_bill_no": "bill1"},
        ),
        (
            "vehicle.transactions.parking.deduct",
            {
                "description": "停车",
                "out_trade_no": "park1",
                "trade_scene": "PARKING",
                "notify_url": "https://merchant.example/notify",
                "amount": {"total": 120},
            },
            "vehicle.transactions.get_order",
            {"out_trade_no": "park1"},
        ),
    ],
)
def test_timeout_reconcile_by_original_identifier(
    credentials, entry, fields, query_entry, query_fields
):
    calls = []
    reply = dict(
        next(case["response"] for case in ROUTES if case["entry"] == query_entry),
        **query_fields,
    )

    def respond(req):
        calls.append(req)
        if len(calls) == 1:
            raise httpx.ReadTimeout("timeout")
        return signed(json.dumps(reply).encode(), credentials[1])

    with httpx.Client(transport=httpx.MockTransport(respond)) as http:
        client = make_client(credentials, http)
        with pytest.raises(WeChatTransportError):
            bind_route(client, entry)(**fields)
        assert response_data(bind_route(client, query_entry)(**query_fields)) == reply
    assert [req.method for req in calls] == ["POST", "GET"]
    assert calls[-1].url.path.endswith("/" + next(iter(query_fields.values())))


def test_gzip_bill_and_receipt_lifecycle(credentials):
    import gzip

    key = credentials[1]
    bill = b"date,amount\n"
    receipt = b"%PDF-1.7 receipt"
    bill_url = "https://api.mch.weixin.qq.com/v3/billdownload/file?token=A%2fb&x=1&x=2"
    receipt_url = (
        "https://api2.mch.weixin.qq.com/v3/transferdownload/signfile?token=456"
    )
    generating = {
        "state": "GENERATING",
        "create_time": "2026-11-20T12:00:00+08:00",
        "update_time": "2026-11-20T12:00:00+08:00",
    }
    ready = {
        **generating,
        "state": "FINISHED",
        "download_url": receipt_url,
        "hash_type": "SHA256",
        "hash_value": hashlib.sha256(receipt).hexdigest().upper(),
    }
    responses = iter(
        [
            signed(
                json.dumps(
                    {
                        "download_url": bill_url,
                        "hash_type": "SHA1",
                        "hash_value": hashlib.sha1(bill).hexdigest(),
                    }
                ).encode(),
                key,
            ),
            httpx.Response(200, content=gzip.compress(bill)),
            signed(json.dumps(generating).encode(), key),
            signed(json.dumps(generating).encode(), key),
            signed(json.dumps(ready).encode(), key),
            httpx.Response(200, content=receipt),
        ]
    )

    def respond(req):
        if req.url.path.endswith("/file"):
            assert req.url.raw_path.endswith(b"?token=A%2fb&x=1&x=2")
        if req.url.path.endswith("/signfile"):
            assert str(req.url) == receipt_url
        verify_request(req, credentials[0], req.content)
        return next(responses)

    with httpx.Client(
        transport=httpx.MockTransport(respond), params={"default": "unused"}
    ) as http:
        client = make_client(credentials, http)
        info = BillAPI(client).get_trade_bill(bill_date="2026-11-20", tar_type="GZIP")
        assert (
            gzip.decompress(
                BillAPI(client).download(**info.model_dump(exclude_unset=True))
            )
            == bill
        )
        api = FundAppAPI(client).mch_transfer.elec_sign
        api.create_receipt(out_bill_no="bill01")
        assert (
            api.get_receipt(out_bill_no="bill01").model_dump(exclude_unset=True)
            == generating
        )
        info = api.get_receipt(out_bill_no="bill01")
        assert (
            api.download(
                download_url=info.download_url,
                hash_type=info.hash_type,
                hash_value=info.hash_value,
            )
            == receipt
        )


@pytest.mark.parametrize("serial_keyword", ["wechat_pay_serial", "wechatpay_serial"])
def test_selected_encryption_key_matches_serial_without_mutating_input(
    credentials, serial_keyword
):
    merchant, key = credentials
    receivers = [
        {
            "name": "接收方",
            "account": "456",
            "amount": 1,
            "type": "MERCHANT_ID",
            "description": "test",
        }
    ]

    def respond(req):
        assert req.headers["Wechatpay-Serial"] == "B1"
        assert (
            decrypt_field(json.loads(req.content)["receivers"][0]["name"], key)
            == "接收方"
        )
        return signed(
            json.dumps(
                next(
                    case["response"]
                    for case in ROUTES
                    if case["entry"] == "profit_sharing.orders.create_order"
                )
            ).encode(),
            key,
        )

    with httpx.Client(transport=httpx.MockTransport(respond)) as http:
        client = PayClient(
            merchant=merchant,
            **{serial_keyword: "B1"},
            platforms=[
                PlatformCredential("OLD", merchant.private_key.public_key()),
                PlatformCredential("B1", key.public_key()),
            ],
            http_client=http,
        )
        ProfitSharingAPI(client).orders.create_order(
            transaction_id="wx1",
            out_order_no="p1",
            receivers=receivers,
            unfreeze_unsplit=False,
        )
        assert receivers[0]["name"] == "接收方"


def test_pay_result_processor_runs_after_verification(credentials):
    responses = iter([signed(b"", credentials[1], 204), httpx.Response(200, json={})])
    decoded = []
    received = []

    def decode(response):
        decoded.append(response.status_code)
        return response.content

    with httpx.Client(transport=httpx.MockTransport(lambda _: next(responses))) as http:
        client = make_client(credentials, http)
        assert (
            client.request(
                "POST",
                "/v3/example",
                response_decoder=decode,
                result_processor=received.append,
            )
            is None
        )
        with pytest.raises(PayCryptoError):
            client.request(
                "POST",
                "/v3/example",
                response_decoder=decode,
                result_processor=received.append,
            )
    assert decoded == [204]
    assert received == [b""]


@pytest.mark.parametrize("status", [200, 400])
def test_pay_intercepts_signed_errcode_before_result_processor(credentials, status):
    response = signed(b'{"errcode":"40013","errmsg":"denied"}', credentials[1], status)
    with httpx.Client(transport=httpx.MockTransport(lambda _: response)) as http:
        client = make_client(credentials, http)
        with pytest.raises(PayAPIError) as caught:
            TransactionsAPI(client).get_order(out_trade_no="missing")
        assert (caught.value.errcode, caught.value.errmsg) == (40013, "denied")
        assert caught.value.response is response


@pytest.mark.parametrize(
    "payload,code",
    [
        (b'{"errcode":"40013","errmsg":"denied"}', 40013),
        (b'{"code":"RESOURCE_NOT_EXISTS","message":"denied"}', "RESOURCE_NOT_EXISTS"),
    ],
)
def test_pay_image_intercepts_json_error(credentials, payload, code):
    response = signed(payload, credentials[1])
    with httpx.Client(transport=httpx.MockTransport(lambda _: response)) as http:
        client = make_client(credentials, http)
        with pytest.raises(PayAPIError) as caught:
            MerchantServiceAPI(client).images.get_image(media_id="missing")
        assert (caught.value.errcode, caught.value.errmsg) == (code, "denied")


@pytest.mark.parametrize(
    "identifiers",
    [
        {},
        {"organization_name": " "},
        {"organization_id": "id", "organization_name": "name"},
    ],
)
def test_organization_query_rejects_invalid_identifiers_before_signing(
    credentials, identifiers
):
    from pydantic import ValidationError

    with httpx.Client(
        transport=httpx.MockTransport(lambda _: pytest.fail("unexpected HTTP request"))
    ) as http:
        client = make_client(credentials, http)
        with pytest.raises(ValidationError, match="exactly one nonempty identifier"):
            OfflineFaceMchAPI(client).organizations.get_organizations(**identifiers)


@pytest.mark.parametrize(
    "overrides, location",
    [
        ({"amount": {"total": 0}}, ("amount", "total")),
        ({"amount": {"total": True}}, ("amount", "total")),
        ({"payer": {}}, ("payer", "openid")),
        (
            {"detail": {"goods_detail": [{"merchant_goods_id": "sku", "quantity": 1}]}},
            ("detail", "goods_detail", 0, "unit_price"),
        ),
    ],
)
def test_jsapi_prepay_rejects_invalid_fields_before_http(
    credentials, overrides, location
):
    from pydantic import ValidationError

    fields = {
        "out_trade_no": "order001",
        "description": "商品",
        "notify_url": "https://merchant.example/notify",
        "amount": {"total": 125},
        "payer": {"openid": "user"},
        **overrides,
    }
    with httpx.Client(
        transport=httpx.MockTransport(lambda _: pytest.fail("unexpected HTTP request"))
    ) as http:
        client = make_client(credentials, http)
        with pytest.raises(ValidationError) as caught:
            TransactionsAPI(client).jsapi.prepay(**fields)
        assert location in [error["loc"] for error in caught.value.errors()]


@pytest.mark.parametrize(
    "entry", ["merchant_service.images.upload", "marketing.favor.media.upload_image"]
)
def test_upload_filename_limit_before_http(credentials, entry):
    def handler(request):
        pytest.fail("Oversize filename reached transport")

    with httpx.Client(transport=httpx.MockTransport(handler)) as http:
        upload = bind_route(make_client(credentials, http), entry)
        with pytest.raises(ValueError, match="filename"):
            upload(filename="a" * 125 + ".png", file=b"data")


@pytest.mark.parametrize("entry", ["get_refund_flow", "get_use_flow"])
def test_favor_flow_rejects_untrusted_signed_download_url(credentials, entry):
    payload = {
        "url": "https://example.invalid/download",
        "hash_type": "SHA1",
        "hash_value": "abc",
    }

    def handler(request):
        return signed(json.dumps(payload).encode(), credentials[1])

    with httpx.Client(transport=httpx.MockTransport(handler)) as http:
        call = getattr(MarketingAPI(make_client(credentials, http)).favor.stocks, entry)
        with pytest.raises(PaySystemError, match="download URL"):
            call(stock_id="stock")


@pytest.mark.parametrize("method", ["get_order", "update_amount", "sync"])
def test_payscore_single_post_payment_becomes_list(credentials, method):
    case = next(
        row for row in ROUTES if row["entry"] == "pay_score.service_order." + method
    )
    args = {**case.get("ids", {}), **case.get("query", {}), **case.get("body", {})}
    app_id = args.pop("appid")
    item = case["response"]["post_payments"][0]
    data = {**case["response"], "post_payments": item}

    def handler(request):
        return signed(json.dumps(data).encode(), credentials[1])

    with httpx.Client(transport=httpx.MockTransport(handler)) as http:
        call = getattr(
            PayScoreAPI(make_client(credentials, http, app_id=app_id)).service_order,
            method,
        )
        result = call(**args)
        assert [response_data(payment) for payment in result.post_payments] == [item]


@pytest.mark.parametrize(
    "payer,sub_appid",
    [
        ({}, None),
        ({"openid": "direct"}, None),
        ({"sp_openid": "s", "sub_openid": "u"}, "wx-sub"),
        ({"sub_openid": "u"}, None),
    ],
)
def test_partner_jsapi_payer_validation(credentials, payer, sub_appid):
    with httpx.Client(
        transport=httpx.MockTransport(lambda req: pytest.fail("sent invalid payer"))
    ) as http:
        api = PartnerTransactionsAPI(make_client(credentials, http))
        with pytest.raises(ValueError):
            api.jsapi.prepay(
                sub_mchid="456",
                sub_appid=sub_appid,
                payer=payer,
                description="goods",
                out_trade_no="order1",
                notify_url="https://example.com/notify",
                amount={"total": 125},
            )


@pytest.mark.parametrize("sp_mchid,sub_mchid", [("other", "456"), ("123", None)])
def test_partner_notification_merchant_validation(credentials, sp_mchid, sub_mchid):
    with httpx.Client() as http:
        client = make_client(credentials, http)
        message = notification(
            credentials[1],
            "TRANSACTION.SUCCESS",
            "transaction",
            {
                "sp_mchid": sp_mchid,
                "sub_mchid": sub_mchid,
                "out_trade_no": "order1",
                "amount": {"total": 125},
                "trade_state": "SUCCESS",
            },
        )
        with pytest.raises(PayCryptoError):
            Notifications(client).parse(
                message.headers, message.content, scenario="partner_payment"
            )
