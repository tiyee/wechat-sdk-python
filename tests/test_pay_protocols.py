import asyncio
import base64
import hashlib
import hmac
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import httpx
import pytest
from account_contracts import bind_route
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.asymmetric import padding as asymmetric_padding
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from pydantic import ValidationError

from wechat_sdk_python.core import WeChatAPIError
from wechat_sdk_python.pay import (
    PayClient,
    PayV2Client,
)
from wechat_sdk_python.pay.frontend import PayFrontend
from wechat_sdk_python.pay.sign import (
    MerchantCredential,
    PayCryptoError,
    PlatformCredential,
)
from wechat_sdk_python.pay.v2.aio_api.micro_pay import MicroPayAPI as AsyncMicroPayAPI
from wechat_sdk_python.pay.v2.api.download_bill import DownloadBillAPI
from wechat_sdk_python.pay.v2.api.micro_pay import MicroPayAPI
from wechat_sdk_python.pay.v2.api.order_query import OrderQueryAPI
from wechat_sdk_python.pay.v2.api.sec_api import SecApiAPI
from wechat_sdk_python.pay.v2.exceptions import (
    PayV2APIError,
    PayV2NetworkError,
    PayV2SystemError,
)
from wechat_sdk_python.pay.v2.frontend import PayV2Frontend

V2_KEY = "0123456789abcdef0123456789abcdef"


def xml(values, root="xml"):
    node = ET.Element(root)
    for k, v in values.items():
        ET.SubElement(node, k).text = v
    return ET.tostring(node, encoding="utf-8")


def read_xml(body):
    return {child.tag: child.text for child in ET.fromstring(body)}


def signature(values, algorithm="MD5"):
    message = "&".join(
        [
            *(k + "=" + v for k, v in sorted(values.items()) if k != "sign" and v),
            "key=" + V2_KEY,
        ]
    ).encode()
    if algorithm == "HMAC-SHA256":
        return hmac.digest(V2_KEY.encode(), message, "sha256").hex().upper()
    return hashlib.md5(message).hexdigest().upper()


V2_RESPONSES = json.loads(
    (Path(__file__).parent / "fixtures/pay_v2_responses.json").read_text()
)


@pytest.mark.parametrize(
    "path,options,certificate",
    [
        ("/pay/orderquery", {}, False),
        ("/secapi/pay/refund", {}, True),
        ("/pay/custom-endpoint", {"require_cert": True}, True),
    ],
)
@pytest.mark.parametrize("body_key", ["data", "json_body", "json"])
def test_v2_direct_request_signs_xml_and_selects_tls_pool(
    path, options, certificate, body_key
):
    def respond(request):
        assert request.method == "POST"
        assert request.url.path == path
        assert request.headers["Content-Type"].startswith("text/xml")
        sent = read_xml(request.content)
        assert sent["mch_id"] == "123" and sent["appid"] == "wx"
        assert sent["out_trade_no"] == "order001" and sent["nonce_str"]
        assert sent["sign"] == signature(sent, "HMAC-SHA256")
        response = {"return_code": "SUCCESS", "result_code": "SUCCESS"}
        response["sign"] = signature(response, "HMAC-SHA256")
        return httpx.Response(200, content=xml(response))

    def unexpected(request):
        pytest.fail("Used the wrong TLS connection")

    values = {"sign_type": "HMAC-SHA256", "out_trade_no": "order001"}
    with (
        httpx.Client(
            transport=httpx.MockTransport(unexpected if certificate else respond)
        ) as plain,
        httpx.Client(
            transport=httpx.MockTransport(respond if certificate else unexpected)
        ) as mtls,
        PayV2Client(
            app_id="wx",
            mch_id="123",
            api_key=V2_KEY,
            http_client=plain,
            cert_http_client=mtls,
        ) as client,
    ):
        result = client.request(
            "POST",
            path,
            **{body_key: values},
            **options,
            result_processor=lambda reply: reply["result_code"],
        )
        assert result == "SUCCESS"
    assert values == {"sign_type": "HMAC-SHA256", "out_trade_no": "order001"}


def test_v2_direct_request_requires_certificate_for_refunds():
    with PayV2Client(app_id="wx", mch_id="123", api_key=V2_KEY) as client:
        with pytest.raises(ValueError, match="TLS certificate"):
            client.request("POST", "/secapi/pay/refund", data={"out_refund_no": "r1"})


V2_CASES = [
    (
        "micro_pay.pay",
        "/pay/micropay",
        False,
        {
            "out_trade_no": "order001",
            "auth_code": "101234",
            "body": "餐费",
            "spbill_create_ip": "127.0.0.1",
            "total_fee": "125",
            "sign_type": "HMAC-SHA256",
        },
    ),
    (
        "order_query.get_order",
        "/pay/orderquery",
        False,
        {"out_trade_no": "order001"},
    ),
    ("sec_api.reverse", "/secapi/pay/reverse", True, {"out_trade_no": "order001"}),
    (
        "sec_api.refund.create_refund",
        "/secapi/pay/refund",
        True,
        {
            "out_trade_no": "order001",
            "out_refund_no": "refund001",
            "refund_fee": "125",
            "total_fee": "125",
        },
    ),
    (
        "refund_query.get_refund",
        "/pay/refundquery",
        False,
        {"out_refund_no": "refund001"},
    ),
    (
        "download_bill.download",
        "/pay/downloadbill",
        False,
        {"bill_date": "20261120"},
    ),
    (
        "download_fund_flow.download",
        "/pay/downloadfundflow",
        True,
        {"bill_date": "20261120", "account_type": "Basic"},
    ),
    (
        "pay_itil.report",
        "/payitil/report",
        False,
        {
            "user_ip": "127.0.0.1",
            "trades": "[]",
            "interface_url": "https://api.mch.weixin.qq.com/pay/micropay",
        },
    ),
    (
        "tools.auth_code_to_open_id.get_open_id",
        "/tools/authcodetoopenid",
        False,
        {"auth_code": "101234"},
    ),
    (
        "mm_pay_mkt_transfers.send_red_pack",
        "/mmpaymkttransfers/sendredpack",
        True,
        {
            "mch_billno": "bill001",
            "re_openid": "u",
            "total_num": "1",
            "total_amount": "100",
            "send_name": "测试",
            "act_name": "发放",
            "remark": "红包",
            "wishing": "祝福",
            "client_ip": "127.0.0.1",
        },
    ),
    (
        "mm_pay_mkt_transfers.get_hb_info",
        "/mmpaymkttransfers/gethbinfo",
        True,
        {"mch_billno": "bill001", "bill_type": "MCHT"},
    ),
    (
        "mch.customs.custom_declare_order",
        "/cgi-bin/mch/customs/customdeclareorder",
        False,
        {
            "transaction_id": "wx-order",
            "customs": "GUANGZHOU",
            "mch_customs_no": "C001",
            "out_trade_no": "order001",
        },
    ),
    (
        "mch.customs.custom_declare_query",
        "/cgi-bin/mch/customs/customdeclarequery",
        False,
        {"transaction_id": "wx-order", "customs": "GUANGZHOU"},
    ),
    (
        "mch.new_customs.custom_declare_redeclare",
        "/cgi-bin/mch/newcustoms/customdeclareredeclare",
        False,
        {
            "transaction_id": "wx-order",
            "customs": "GUANGZHOU",
            "mch_customs_no": "C001",
        },
    ),
    (
        "face.get_wx_pay_face_auth_info",
        "/face/get_wxpayface_authinfo",
        False,
        {
            "rawdata": "from-device",
            "store_id": "store",
            "store_name": "test",
            "device_id": "device",
        },
    ),
]


_V2_OPTIONAL_SUCCESS_FIELDS = {
    "/pay/micropay": ("cash_fee",),
    "/mmpaymkttransfers/sendredpack": ("send_listid",),
    "/pay/refundquery": ("total_fee", "cash_fee", "refund_fee", "coupon_refund_fee"),
    "/secapi/pay/refund": ("total_fee", "cash_fee"),
}


@pytest.mark.parametrize(
    "entry,path,cert,params,omitted",
    [
        (*case, omitted)
        for case in V2_CASES
        for omitted in (
            [(), _V2_OPTIONAL_SUCCESS_FIELDS[case[1]]]
            if case[1] in _V2_OPTIONAL_SUCCESS_FIELDS
            else [()]
        )
    ],
)
def test_v2_contract(entry, path, cert, params, omitted):
    def respond(req):
        assert req.method == "POST" and req.url.path == path
        assert req.url.host == (
            "payapp.weixin.qq.com"
            if entry.startswith("face.")
            else "api.mch.weixin.qq.com"
        )
        data = read_xml(req.content)
        assert all(data[k] == v for k, v in params.items())
        assert (
            data["mch_id"] == "123"
            and data["wxappid" if entry.endswith("send_red_pack") else "appid"] == "wx"
        )
        algo = data.get("sign_type", "MD5")
        assert data["sign"] == signature(data, algo)
        if path.endswith("downloadfundflow"):
            assert algo == "HMAC-SHA256"
        if ".download" in entry:
            return httpx.Response(200, content=b"date,amount\n")
        result = {
            "return_code": "SUCCESS",
            "result_code": "SUCCESS",
            "mch_id": "123",
            "appid": "wx",
        }
        result.update(V2_RESPONSES[path])
        for field in omitted:
            result.pop(field)
        if entry.startswith("face."):
            result.update(authinfo="device-credential", expires_in="3600")
        if not entry.startswith(("mm_pay_mkt_transfers.", "pay_itil.")):
            result["sign"] = signature(result, algo)
        return httpx.Response(200, content=xml(result))

    def wrong_pool(req):
        pytest.fail("wrong merchant certificate pool")

    with (
        httpx.Client(
            transport=httpx.MockTransport(respond if not cert else wrong_pool)
        ) as plain,
        httpx.Client(
            transport=httpx.MockTransport(respond if cert else wrong_pool)
        ) as mtls,
    ):
        with PayV2Client(
            appid="wx",
            mchid="123",
            api_key=V2_KEY,
            http_client=plain,
            cert_http_client=mtls,
        ) as client:
            method = bind_route(client, entry)
            identifier = (
                "get_wxpayface_authinfo"
                if entry.startswith("face.")
                else "POST " + path
            )
            assert method.__doc__.splitlines()[0] == f"接口英文名：{identifier}."
            result = method(**params)
            if ".download" in entry:
                assert result == b"date,amount\n"
            elif entry.startswith("face."):
                assert (
                    result.auth_info == result.authinfo == "device-credential"
                    and result.expires_in == "3600"
                )
            else:
                assert result.result_code == "SUCCESS"
                for field in omitted:
                    assert (
                        getattr(result, field) is None
                        and field not in result.model_fields_set
                    )
        assert not plain.is_closed and not mtls.is_closed


def test_v2_unknown_payment_queries_original_order_and_errors():
    paths = []

    def respond(req):
        fields = read_xml(req.content)
        paths.append(req.url.path)
        if req.url.path.endswith("micropay"):
            raise httpx.ReadTimeout("timeout")
        if len(paths) == 2:
            assert fields["out_trade_no"] == "order001"
            assert "result_processor" not in fields
            assert "response_decoder" not in fields
            data = {
                "return_code": "SUCCESS",
                "result_code": "SUCCESS",
                "trade_state": "SUCCESS",
            }
            data["sign"] = signature(data)
        elif len(paths) == 3:
            data = {
                "return_code": "SUCCESS",
                "result_code": "FAIL",
                "err_code": "ORDERNOTEXIST",
                "err_code_des": "missing",
            }
            data["sign"] = signature(data)
        elif len(paths) == 4:
            data = {
                "return_code": "SUCCESS",
                "result_code": "SUCCESS",
                "trade_state": "SUCCESS",
                "sign": "bad",
            }
        else:
            data = {
                "return_code": "FAIL",
                "return_msg": "not available",
                "error_code": "20002",
            }
        return httpx.Response(
            400 if data.get("return_code") == "FAIL" else 200, content=xml(data)
        )

    with httpx.Client(transport=httpx.MockTransport(respond)) as http:
        with PayV2Client(
            appid="wx", mchid="123", api_key=V2_KEY, http_client=http
        ) as client:
            with pytest.raises(PayV2NetworkError):
                MicroPayAPI(client).pay(**V2_CASES[0][3])
            assert (
                OrderQueryAPI(client).get_order(
                    out_trade_no="order001",
                    response_decoder=lambda response: read_xml(response.content)[
                        "trade_state"
                    ],
                    result_processor=str.lower,
                )
                == "success"
            )
            with pytest.raises(WeChatAPIError, match="ORDERNOTEXIST"):
                OrderQueryAPI(client).get_order(out_trade_no="missing")
            with pytest.raises(PayCryptoError):
                OrderQueryAPI(client).get_order(
                    out_trade_no="order001",
                    response_decoder=lambda _: pytest.fail(
                        "decoder ran before signature verification"
                    ),
                )
            with pytest.raises(PayV2APIError, match="20002") as caught:
                DownloadBillAPI(client).download(bill_date="20260101")
            assert caught.value.status_code == 400
            assert caught.value.client is client
            assert caught.value.request is caught.value.response.request
            assert (
                read_xml(caught.value.response.content)["error_code"]
                == caught.value.errcode
            )
            with pytest.raises(ValueError, match="TLS certificate"):
                SecApiAPI(client).reverse(out_trade_no="order001")
    assert paths[:2] == ["/pay/micropay", "/pay/orderquery"]


def test_v2_signed_system_error():
    data = {
        "return_code": "SUCCESS",
        "result_code": "FAIL",
        "err_code": "SYSTEMERROR",
        "err_code_des": "system busy",
    }
    data["sign"] = signature(data)
    with httpx.Client(
        transport=httpx.MockTransport(lambda _: httpx.Response(200, content=xml(data)))
    ) as http:
        client = PayV2Client(appid="wx", mchid="123", api_key=V2_KEY, http_client=http)
        with pytest.raises(PayV2SystemError) as caught:
            OrderQueryAPI(client).get_order(out_trade_no="order001")
        assert (caught.value.code, caught.value.retryable) == ("SYSTEMERROR", False)


def test_v2_signed_result_with_errcode():
    data = {
        "return_code": "SUCCESS",
        "result_code": "SUCCESS",
        "errcode": "42",
        "errmsg": "denied",
    }
    data["sign"] = signature(data)
    response = httpx.Response(200, content=xml(data))
    with httpx.Client(transport=httpx.MockTransport(lambda _: response)) as http:
        client = PayV2Client(appid="wx", mchid="123", api_key=V2_KEY, http_client=http)
        with pytest.raises(PayV2APIError) as caught:
            OrderQueryAPI(client).get_order(out_trade_no="order001")
        assert (caught.value.errcode, caught.value.errmsg) == (42, "denied")


def test_v2_refund_notification():
    with PayV2Client(appid="wx", mchid="123", api_key=V2_KEY) as client:
        data = {
            "out_refund_no": "refund001",
            "transaction_id": "wx-order",
            "out_trade_no": "order001",
            "refund_id": "wx-refund",
            "total_fee": "125",
            "settlement_refund_fee": "125",
            "refund_recv_accout": "account",
            "refund_account": "REFUND_SOURCE_RECHARGE_FUNDS",
            "refund_request_source": "API",
            "cash_refund_fee": "125",
            "refund_status": "SUCCESS",
            "refund_fee": "125",
        }
        pad = padding.PKCS7(128).padder()
        padded = pad.update(xml(data, root="root")) + pad.finalize()
        cipher = Cipher(
            algorithms.AES(hashlib.md5(V2_KEY.encode()).hexdigest().encode()),
            modes.ECB(),
        ).encryptor()
        envelope = {
            "return_code": "SUCCESS",
            "appid": "wx",
            "mch_id": "123",
            "req_info": base64.b64encode(
                cipher.update(padded) + cipher.finalize()
            ).decode(),
        }
        for _ in range(2):
            refund = client.decrypt_refund_notification(xml(envelope))
            assert refund.refund_recv_account == refund.refund_recv_accout == "account"
            assert refund.model_dump(exclude_unset=True) == data
        assert read_xml(client.refund_acknowledgement())["return_code"] == "SUCCESS"
        with pytest.raises(PayCryptoError):
            client.decrypt_refund_notification(xml({**envelope, "req_info": "invalid"}))
        with pytest.raises(PayCryptoError):
            client.decrypt_refund_notification(xml({**envelope, "mch_id": "456"}))


@pytest.fixture(scope="module", name="private_key")
def private_key_fixture():
    return rsa.generate_private_key(public_exponent=65537, key_size=2048)


def test_pay_credentials_accept_canonical_and_legacy_names(private_key):
    merchant = MerchantCredential(mch_id="123", serial="A1", private_key=private_key)
    assert merchant.mch_id == merchant.mchid == "123"
    assert merchant == MerchantCredential(
        mchid="123", serial="A1", private_key=private_key
    )
    for ids in ({"app_id": "wx", "mch_id": "123"}, {"appid": "wx", "mchid": "123"}):
        with PayV2Client(**ids, api_key=V2_KEY) as client:
            assert client.app_id == client.appid == "wx"
            assert client.mch_id == client.mchid == "123"


@pytest.fixture(name="make_frontend")
def make_frontend_fixture(private_key):
    clients = []

    def create(app_id):
        client = PayClient(
            app_id=app_id,
            merchant=MerchantCredential("123", "A1", private_key),
            platforms=[PlatformCredential("B1", private_key.public_key())],
        )
        clients.append(client)
        return PayFrontend(client)

    yield create
    for client in clients:
        client.close()


@pytest.mark.parametrize("appid", ["wx-ordinary", "wx-combine", "wx-sub"])
@pytest.mark.parametrize("channel", ["jsapi", "miniapp", "app", "ios"])
def test_frontend_payment_signature(make_frontend, private_key, appid, channel):
    app = channel in {"app", "ios"}
    frontend = make_frontend("wx-sp" if appid == "wx-sub" else appid)
    options = {}
    if appid == "wx-sub":
        options["sub_app_id" if channel in {"app", "miniapp"} else "sub_appid"] = appid
        if app:
            options["sub_mch_id" if channel == "app" else "sub_mchid"] = "456"
    params = frontend.payment(channel=channel, prepay_id="wx-prepay", **options)
    if app:
        assert params["partnerId"] == ("456" if appid == "wx-sub" else "123")
    package = params["prepayId" if app else "package"]
    assert package == ("wx-prepay" if app else "prepay_id=wx-prepay")
    message = (
        f"{appid}\n{params['timeStamp']}\n{params['nonceStr']}\n{package}\n".encode()
    )
    private_key.public_key().verify(
        base64.b64decode(params["sign" if app else "paySign"]),
        message,
        asymmetric_padding.PKCS1v15(),
        hashes.SHA256(),
    )
    assert ("appId" in params) == (channel != "miniapp")


def test_frontend_business_views(make_frontend):
    frontend = make_frontend("wx")
    assert frontend.medical(channel="miniapp", mix_trade_no="mix1") == {
        "mixTradeNo": "mix1"
    }
    assert (
        frontend.medical(channel="jsapi", mix_trade_no="mix1", prepay_id="wx-prepay")[
            "package"
        ]
        == "prepay_id=wx-prepay"
    )
    data = frontend.transfer(channel="app", package_info="x&y")
    assert parse_qs(data["query"])["package"] == ["x&y"]
    for channel in ("app", "jsapi", "miniapp", "miniapp_legacy"):
        assert frontend.score_confirm(channel=channel, package="p")
    assert (
        frontend.parking(
            channel="miniapp", openid="u", plate_number="粤B12345", plate_color="BLUE"
        )["extraData"]["trade_scene"]
        == "PARKING"
    )
    assert frontend.parking_repayment(channel="app", open_id="u")["path"].startswith(
        "pages/invest_list/invest_list?"
    )


def test_v2_frontend_signatures():
    with PayV2Client(appid="wx", mchid="123", api_key=V2_KEY) as client:
        frontend = PayV2Frontend(client)
        for channel in ("app", "jsapi", "miniapp", "miniapp_legacy"):
            view = frontend.score_detail(
                channel=channel, service_id="s", out_order_no="o"
            )
            fields = view.get("extraData") or {
                k: v[0]
                for k, v in parse_qs(view.get("query", view.get("queryString"))).items()
            }
            assert fields["sign"] == signature(fields, "HMAC-SHA256")
        params = frontend.coupon_plugin(
            coupons=[{"stock_id": "s", "out_request_no": "r"}]
        )
        assert params["sign"] == signature(
            {"stock_id0": "s", "out_request_no0": "r", "send_coupon_merchant": "123"},
            "HMAC-SHA256",
        )
        url = frontend.coupon_url(stock_id="s", out_request_no="r", open_id="u")
        fields = {k: v[0] for k, v in parse_qs(urlsplit(url).query).items()}
        assert fields["sign"] == signature(fields, "HMAC-SHA256")
        assert urlsplit(url).fragment == "wechat_pay&wechat_redirect"


@pytest.mark.parametrize(
    "method,wire_method,values,response,signed_fields",
    [
        (
            "send_work_wx_red_pack",
            "sendworkwxredpack",
            dict(
                mch_bill_no="order",
                re_open_id="member",
                total_amount=100,
                wishing="祝福",
                act_name="活动",
                remark="备注",
                agent_id=1,
            ),
            dict(
                mch_billno="order",
                wxappid="corp",
                re_openid="member",
                total_amount="100",
            ),
            (
                "act_name",
                "mch_billno",
                "mch_id",
                "nonce_str",
                "re_openid",
                "total_amount",
                "wxappid",
            ),
        ),
        (
            "query_work_wx_red_pack",
            "queryworkwxredpack",
            dict(mch_bill_no="order"),
            dict(mch_billno="order", detail_id="红包", status="RECEIVED"),
            (),
        ),
        (
            "promotion.pay_ww_sp_trans_to_pocket",
            "promotion.paywwsptrans2pocket",
            dict(
                partner_trade_no="order",
                open_id="member",
                amount=125,
                desc="报销",
                check_name="NO_CHECK",
                sp_bill_create_ip="127.0.0.1",
                ww_msg_type="NORMAL_MSG",
                act_name="报销",
            ),
            dict(
                partner_trade_no="order", payment_no="单号", payment_time="2026-12-01"
            ),
            (
                "amount",
                "appid",
                "desc",
                "mch_id",
                "nonce_str",
                "openid",
                "partner_trade_no",
                "ww_msg_type",
            ),
        ),
        (
            "promotion.query_ww_sp_trans_to_pocket",
            "promotion.querywwsptrans2pocket",
            dict(partner_trade_no="order"),
            dict(partner_trade_no="order", detail_id="单号", status="SUCCESS"),
            (),
        ),
    ],
)
def test_wecom_pay_uses_certificate_and_both_signatures(
    method, wire_method, values, response, signed_fields
):
    def handle(request):
        assert request.url.path == "/mmpaymkttransfers/" + wire_method.replace(".", "/")
        assert request.url.host == "api.mch.weixin.qq.com"
        body = read_xml(request.content)
        assert body["sign"] == signature(body)
        assert body["mch_id"] == "merchant"
        assert (
            body["wxappid" if wire_method == "sendworkwxredpack" else "appid"] == "corp"
        )
        if signed_fields:
            canonical = "&".join(
                [
                    *(key + "=" + body[key] for key in signed_fields),
                    "secret=work-secret",
                ]
            )
            assert (
                body["workwx_sign"]
                == hashlib.md5(canonical.encode()).hexdigest().upper()
            )
        else:
            assert "workwx_sign" not in body
        data = dict(
            mch_id="merchant", return_code="SUCCESS", result_code="SUCCESS", **response
        )
        if "redpack" in wire_method:
            data["sign"] = signature(data)
        return httpx.Response(200, content=xml(data))

    with httpx.Client(transport=httpx.MockTransport(handle)) as cert_http:
        with PayV2Client(
            appid="corp",
            mchid="merchant",
            api_key=V2_KEY,
            secret_id="work-secret",
            cert_http_client=cert_http,
        ) as client:
            resource = bind_route(client, f"mm_pay_mkt_transfers.{method}")
            assert (
                resource.__func__
                is bind_route(client, f"mm_pay_mkt_transfers.{wire_method}").__func__
            )
            result = resource(**values)
            assert result.result_code == "SUCCESS"
            if "mch_billno" in response:
                assert result.mch_bill_no == result.mch_billno == response["mch_billno"]
    with PayV2Client(appid="corp", mchid="merchant", api_key=V2_KEY) as client:
        with pytest.raises(ValueError, match="certificate"):
            bind_route(client, f"mm_pay_mkt_transfers.{method}")(**values)


WORK_REDPACK = dict(
    mch_billno="order",
    re_openid="recipient",
    wishing="祝福",
    act_name="活动",
    remark="奖励",
    total_amount=100,
)
WORK_EMPLOYEE_PAYMENT = dict(
    partner_trade_no="order",
    openid="member",
    desc="报销",
    check_name="NO_CHECK",
    spbill_create_ip="127.0.0.1",
    ww_msg_type="NORMAL_MSG",
    act_name="报销",
    amount=125,
)


@pytest.mark.parametrize(
    ("method", "values", "field"),
    [
        (
            "sendworkwxredpack",
            {**WORK_REDPACK, "sender_name": "活动", "agentid": "1"},
            "sender_name",
        ),
        ("sendworkwxredpack", {**WORK_REDPACK, "total_amount": "99"}, "scene_id"),
        (
            "sendworkwxredpack",
            {**WORK_REDPACK, "total_amount": 20001, "scene_id": " "},
            "scene_id",
        ),
        ("sendworkwxredpack", {**WORK_REDPACK, "total_amount": "1.00"}, "total_amount"),
        (
            "promotion.paywwsptrans2pocket",
            {**WORK_EMPLOYEE_PAYMENT, "check_name": "FORCE_CHECK"},
            "re_user_name",
        ),
        (
            "promotion.paywwsptrans2pocket",
            {
                **WORK_EMPLOYEE_PAYMENT,
                "check_name": "FORCE_CHECK",
                "re_user_name": "  ",
            },
            "re_user_name",
        ),
        (
            "promotion.paywwsptrans2pocket",
            {
                **WORK_EMPLOYEE_PAYMENT,
                "ww_msg_type": "APPROVAL_MSG",
                "approval_type": 1,
            },
            "approval_number",
        ),
        (
            "promotion.paywwsptrans2pocket",
            {
                **WORK_EMPLOYEE_PAYMENT,
                "ww_msg_type": "APPROVAL_MSG",
                "approval_number": "ticket",
            },
            "approval_type",
        ),
        (
            "promotion.paywwsptrans2pocket",
            {
                **WORK_EMPLOYEE_PAYMENT,
                "ww_msg_type": "APPROVAL_MSG",
                "approval_number": "ticket",
                "approval_type": "2",
            },
            "approval_type",
        ),
    ],
)
def test_wecom_pay_rejects_inconsistent_fields_before_signing(method, values, field):
    with PayV2Client(appid="corp", mchid="merchant", api_key=V2_KEY) as client:
        with pytest.raises(ValueError, match=field):
            bind_route(client, f"mm_pay_mkt_transfers.{method}")(**values)


@pytest.mark.parametrize(
    ("method", "values"),
    [
        ("sendworkwxredpack", {**WORK_REDPACK, "total_amount": "00100"}),
        (
            "sendworkwxredpack",
            {
                **WORK_REDPACK,
                "total_amount": 20000,
                "sender_name": "活动",
                "agentid": "",
            },
        ),
        (
            "sendworkwxredpack",
            {
                **WORK_REDPACK,
                "total_amount": "99",
                "scene_id": "PRODUCT_4",
                "agentid": "1",
            },
        ),
        (
            "sendworkwxredpack",
            {**WORK_REDPACK, "total_amount": 20001, "scene_id": "PRODUCT_4"},
        ),
        (
            "promotion.paywwsptrans2pocket",
            {
                **WORK_EMPLOYEE_PAYMENT,
                "amount": "00125",
                "check_name": "FORCE_CHECK",
                "re_user_name": "张三",
                "ww_msg_type": "APPROVAL_MSG",
                "approval_number": "000123",
                "approval_type": "1",
            },
        ),
    ],
)
def test_wecom_pay_signs_valid_conditional_fields_as_supplied(method, values):
    def handle(request):
        sent = read_xml(request.content)
        for key, value in values.items():
            if value == "":
                assert key not in sent
            else:
                assert sent[key] == str(value)
        assert sent["sign"] == signature(sent)
        data = {
            "return_code": "SUCCESS",
            "result_code": "SUCCESS",
            "mch_id": "merchant",
        }
        if method == "sendworkwxredpack":
            data.update(
                wxappid="corp",
                mch_billno="order",
                re_openid="recipient",
                total_amount=sent["total_amount"],
            )
            data["sign"] = signature(data)
        else:
            data.update(
                partner_trade_no="order",
                payment_no="payment",
                payment_time="2026-12-01",
            )
        return httpx.Response(200, content=xml(data))

    with httpx.Client(transport=httpx.MockTransport(handle)) as http:
        with PayV2Client(
            appid="corp",
            mchid="merchant",
            api_key=V2_KEY,
            secret_id="work-secret",
            cert_http_client=http,
        ) as client:
            assert (
                bind_route(client, f"mm_pay_mkt_transfers.{method}")(
                    **values
                ).result_code
                == "SUCCESS"
            )


@pytest.mark.parametrize("api_type", [MicroPayAPI, AsyncMicroPayAPI])
def test_v2_validates_xml_fields_before_signing_and_preserves_wire_values(api_type):
    sent = []

    def respond(request):
        sent.append(read_xml(request.content))
        assert sent[-1]["sign"] == signature(sent[-1])
        response = {"return_code": "SUCCESS", "result_code": "SUCCESS"}
        return httpx.Response(
            200, content=xml({**response, "sign": signature(response)})
        )

    async def exercise():
        transport = httpx.MockTransport(respond)
        with httpx.Client(transport=transport) as http:
            async with httpx.AsyncClient(transport=transport) as async_http:
                async with PayV2Client(
                    app_id="app",
                    mch_id="merchant",
                    api_key=V2_KEY,
                    http_client=http,
                    async_http_client=async_http,
                ) as client:
                    pay = api_type(client).pay
                    params = dict(
                        out_trade_no="order",
                        body="商品",
                        total_fee="00125",
                        sp_bill_create_ip="127.0.0.1",
                        auth_code="code",
                        result_processor=lambda body: body["return_code"],
                    )
                    for invalid, field in (
                        ({"total_fee": "1.25"}, "total_fee"),
                        ({"extension": {"unsupported": 1}}, "extension"),
                        ({"scene_info": {"invalid": object()}}, "scene_info"),
                    ):
                        with pytest.raises(ValidationError, match=field):
                            result = pay(**{**params, **invalid})
                            if api_type is AsyncMicroPayAPI:
                                await result
                    result = pay(**params, detail={"items": [0, None]}, extension="00")
                    if api_type is AsyncMicroPayAPI:
                        result = await result
                    assert result == "SUCCESS"

    asyncio.run(exercise())
    (body,) = sent
    assert body["total_fee"] == "00125" and body["extension"] == "00"
    assert json.loads(body["detail"]) == {"items": [0, None]}
    assert body["spbill_create_ip"] == "127.0.0.1" and "result_processor" not in body
