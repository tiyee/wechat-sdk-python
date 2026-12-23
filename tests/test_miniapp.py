import hashlib
import hmac
import inspect
import json
import keyword
import re
from io import BytesIO
from pathlib import Path

import httpx
import pytest
from account_contracts import (
    PNG,
    account_credentials,
    bind_route,
    mock_account,
    parts,
    response_data,
)
from pydantic import ValidationError

from wechat_sdk_python.core import WeChatAPIError, WeChatTransportError
from wechat_sdk_python.miniapp import MiniAppClient
from wechat_sdk_python.miniapp.api.b2b.bill import BillAPI
from wechat_sdk_python.miniapp.api.charge import ChargeAPI
from wechat_sdk_python.miniapp.api.cloud_base.storage import StorageAPI
from wechat_sdk_python.miniapp.api.img_ocr.ocr import OcrAPI
from wechat_sdk_python.miniapp.api.immediate_delivery.deliver_by_business import (
    DeliverByBusinessAPI,
)
from wechat_sdk_python.miniapp.api.kf_mgnt.kf_management import KfManagementAPI
from wechat_sdk_python.miniapp.api.mini_drama.authorize_drama import AuthorizeDramaAPI
from wechat_sdk_python.miniapp.api.mini_drama.vod_media import VodMediaAPI
from wechat_sdk_python.miniapp.api.mp_message_management.subscribe_message import (
    SubscribeMessageAPI,
)
from wechat_sdk_python.miniapp.api.open_api_mgnt import OpenApiMgntAPI
from wechat_sdk_python.miniapp.api.plugin_management import PluginManagementAPI
from wechat_sdk_python.miniapp.api.qr_code_link.qr_code import QrCodeAPI
from wechat_sdk_python.miniapp.api.sec_center.sec_check import SecCheckAPI
from wechat_sdk_python.miniapp.api.user_info.internet import InternetAPI
from wechat_sdk_python.miniapp.api.user_info.phone_number import PhoneNumberAPI
from wechat_sdk_python.miniapp.api.user_login import UserLoginAPI
from wechat_sdk_python.miniapp.api.virtual_payment import VirtualPaymentAPI
from wechat_sdk_python.miniapp.api.wx_service_market import WxServiceMarketAPI
from wechat_sdk_python.miniapp.events import Callback, parse_event

FIXTURES = Path(__file__).parent / "fixtures"
SERVER = "https://developers.weixin.qq.com/miniprogram/dev/server/"


def read_cases(filename):
    return [json.loads(line) for line in (FIXTURES / filename).read_text().splitlines()]


ROUTES = read_cases("miniapp_routes.jsonl")
EVENTS = read_cases("miniapp_events.jsonl")


@pytest.mark.parametrize(
    "method, args, field",
    [
        ("get_recent_average_usage", {"spuId": ""}, "spuId"),
        ("get_recent_average_usage", {"spuId": "   "}, "spuId"),
        ("get_usage_detail", {"spuId": "spu", "offset": -1, "limit": 1}, "offset"),
        ("get_usage_detail", {"spuId": "spu", "offset": 0, "limit": 21}, "limit"),
        ("get_usage_detail", {"spuId": "spu", "offset": 0, "limit": "20"}, "limit"),
    ],
)
def test_charge_rejects_invalid_query_before_http(method, args, field):
    with mock_account(
        MiniAppClient, lambda _: pytest.fail("unexpected HTTP request")
    ) as client:
        with pytest.raises(ValidationError) as caught:
            getattr(ChargeAPI(client), method)(**args)
        assert caught.value.errors()[0]["loc"] == (field,)


def test_plan_coverage():
    inventory = (
        FIXTURES.parents[1] / "docs/微信小程序服务端文档页面清单.md"
    ).read_text()
    paths = set(re.findall(r"  - MD：" + re.escape(SERVER) + r"(.+)", inventory))
    active = {
        p
        for p in paths
        if (p.startswith("API/") and "/api_" in p) or p.startswith("ad/")
    }
    events = {p for p in paths if p.startswith("event_push/")}
    assert len(ROUTES) == len(active) == 437
    assert len(EVENTS) == len(events) == 32
    assert {row["document"] for row in ROUTES} == active
    assert {row[0] for row in EVENTS} == events


def test_session_key_query_validates_the_signature_method_before_http():
    with mock_account(
        MiniAppClient, lambda _: pytest.fail("unexpected HTTP request")
    ) as client:
        with pytest.raises(ValidationError, match="sig_method"):
            InternetAPI(client).get_user_encrypt_key(
                "user", "signature", sig_method="md5"
            )


def test_callback_check_rejects_unknown_operator_before_http():
    with mock_account(
        MiniAppClient, lambda _: pytest.fail("unexpected HTTP request")
    ) as client:
        with pytest.raises(ValidationError, match="check_operator"):
            OpenApiMgntAPI(client).callback_check("ping", "unknown")


def test_json_body_is_validated_before_virtual_payment_signing(monkeypatch):
    with mock_account(
        MiniAppClient, lambda _: pytest.fail("unexpected HTTP request")
    ) as client:
        monkeypatch.setattr(
            client, "_xpay", lambda *a, **kw: pytest.fail("unexpected signing")
        )
        with pytest.raises(ValidationError, match="upload_item"):
            VirtualPaymentAPI(client).start_upload_goods([{"id": object()}], 0)


def test_service_market_body_preserves_wire_alias_and_nested_json():
    bodies = []

    def handle(request):
        bodies.append(json.loads(request.content))
        return httpx.Response(200, json={"errcode": 0})

    with mock_account(MiniAppClient, handle) as client:
        data = {"count": 0, "items": [], "cursor": None}
        WxServiceMarketAPI(client).invoke_service(
            "service", "api", data, "id", async_=False
        )
        WxServiceMarketAPI(client).invoke_service("service", "api", data, "id")
        with pytest.raises(ValidationError):
            WxServiceMarketAPI(client).invoke_service(
                "service", "api", {"x": float("nan")}, "id"
            )

    expected = {"service": "service", "api": "api", "data": data, "client_msg_id": "id"}
    assert bodies == [{**expected, "async": False}, expected]


@pytest.mark.parametrize("case", ROUTES, ids=[r["method"] for r in ROUTES])
def test_public_route(case):
    doc, entry, official = case["document"], case["method"], case["official"]
    verb, path, query, body, files = (
        case[k] for k in ("verb", "path", "query", "body", "files")
    )
    response = case["response"]
    binary = response == "@binary"
    seen = []

    def handler(request):
        seen.append(request)
        assert (request.method, request.url.path) == (verb, path)
        expected = dict(query)
        if entry.startswith("ad."):
            expected = {
                k: json.dumps(v, separators=(",", ":"))
                if isinstance(v, (dict, list))
                else v
                for k, v in expected.items()
            }
        assert sorted(request.url.params.multi_items()) == sorted(
            httpx.QueryParams(expected).multi_items()
        )
        if files:
            form = parts(request)
            assert form.keys() == body.keys()
            for k, v in body.items():
                assert form[k].get_payload(decode=True) == (
                    PNG if k in files else str(v).encode()
                )
        elif body is not None:
            assert request.headers["content-type"] == "application/json"
            assert json.loads(request.content) == body
        else:
            assert not request.content
        return (
            httpx.Response(200, content=PNG)
            if binary
            else httpx.Response(200, json=response)
        )

    kwargs = {**query, **((body or {}).get("PostData", body) or {})}
    config = account_credentials(entry, kwargs)
    with mock_account(MiniAppClient, handler, **config) as client:
        method = bind_route(client, entry)
        header, purpose, details = inspect.getdoc(method).split("\n\n", 2)
        assert header == f"接口英文名：{official}."
        assert purpose.startswith("该接口用于") and purpose.endswith("。")
        assert SERVER + doc in details and SERVER + doc[:-3] + ".html" in details
        assert "access_token" not in inspect.signature(method).parameters
        kwargs.pop("access_token", None)
        kwargs.pop("grant_type", None)
        kwargs.update((k, BytesIO(PNG)) for k in files)
        result = method(
            **{k + "_" if keyword.iskeyword(k) else k: v for k, v in kwargs.items()}
        )
        assert response_data(result) == (PNG if binary else response)
        assert all(not kwargs[k].closed for k in files)
    assert len(seen) == 1


@pytest.mark.parametrize(
    "response",
    [
        {"openid": "user", "session_key": "key"},
        {"openid": "user", "session_key": "key", "unionid": "union"},
    ],
)
def test_login(response):
    def handler(request):
        assert dict(request.url.params) == {
            "appid": "app",
            "secret": "secret",
            "js_code": "once",
            "grant_type": "authorization_code",
        }
        assert not request.content
        return httpx.Response(200, json=response)

    with mock_account(MiniAppClient, handler) as client:
        login = UserLoginAPI(client)
        assert login.code2_session == login.code_to_session
        assert login.code_to_session("once").model_dump(exclude_unset=True) == response


@pytest.mark.parametrize("failure", ["timeout", "503", "invalid-code", "malformed"])
def test_login_failures(failure):
    calls = []

    def handler(request):
        calls.append(request)
        if failure == "timeout":
            raise httpx.ReadTimeout("private-url", request=request)
        if failure == "invalid-code":
            return httpx.Response(
                200, json={"errcode": 40029, "errmsg": "invalid js_code"}
            )
        return httpx.Response(503 if failure == "503" else 200, content=b"unavailable")

    with mock_account(
        MiniAppClient, handler, max_retries=2, secret_id="private-secret"
    ) as client:
        with pytest.raises(
            WeChatAPIError if failure == "invalid-code" else WeChatTransportError
        ) as caught:
            UserLoginAPI(client).code2_session("once")
    assert len(calls) == 1
    assert "private-secret" not in str(caught.value)
    if failure == "invalid-code":
        assert caught.value.code == 40029


def test_stable_token_used_for_phone():
    def handler(request):
        if request.url.path == "/cgi-bin/stable_token":
            assert not request.url.params
            assert json.loads(request.content) == {
                "appid": "app",
                "secret": "secret",
                "grant_type": "client_credential",
                "force_refresh": False,
            }
            return httpx.Response(200, json={"access_token": "new", "expires_in": 7200})
        assert dict(request.url.params) == {"access_token": "new"}
        assert json.loads(request.content) == {"code": "phone-code"}
        return httpx.Response(200, json={"phone_info": {"phoneNumber": "test"}})

    with mock_account(MiniAppClient, handler, stored_token=None) as client:
        assert (
            PhoneNumberAPI(client).get_phone_number("phone-code").phone_info.phoneNumber
            == "test"
        )


def test_signed_virtual_payment():
    def handler(request):
        body = request.content
        assert json.loads(body) == {"openid": "用户", "env": 0, "user_ip": "127.0.0.1"}
        assert (
            request.url.params["pay_sig"]
            == hmac.new(
                b"app-key", b"/xpay/query_user_balance&" + body, hashlib.sha256
            ).hexdigest()
        )
        assert (
            request.url.params["signature"]
            == hmac.new(b"session-key", body, hashlib.sha256).hexdigest()
        )
        return httpx.Response(200, json={"balance": 7})

    with mock_account(MiniAppClient, handler, app_key="app-key") as client:
        assert VirtualPaymentAPI(client).query_user_balance(
            "用户", 0, "127.0.0.1", session_key="session-key"
        ).model_dump(exclude_unset=True) == {"balance": 7}


@pytest.mark.parametrize("case", EVENTS, ids=[e[1] for e in EVENTS])
def test_callback_replay(case):
    path, name, payload, result = case
    event = parse_event(json.dumps(payload))
    assert (
        event.name == name and event.spec.document == path and event.payload == payload
    )
    reply = event.reply(**result)
    if reply != b"success":
        data = json.loads(reply)
        assert data["ToUserName"] == payload["FromUserName"]
        assert data["FromUserName"] == payload["ToUserName"]
        assert all(data[k] == v for k, v in result.items())
        if name == "add_waybill":
            assert (
                data["Token"] == payload["Token"]
                and data["OrderID"] == payload["OrderID"]
            )


def test_callback_rejects_invalid_signatures_and_unknown_events():
    callback = Callback("token")
    with pytest.raises(ValueError, match="signature"):
        callback.receive(b"{}", timestamp="123", nonce="abc", signature="invalid")
    with pytest.raises(ValueError, match="Unknown"):
        parse_event('{"Event":"unknown"}')


def test_callback_xml():
    event = parse_event(
        "<xml><Event>USER_INFO_MODIFIED</Event><items>1</items><items>2</items></xml>"
    )
    assert event.name == "user_info_modified"
    assert event.payload["items"] == ["1", "2"] and event.reply() == b"success"


def test_download_json_error():
    with mock_account(
        MiniAppClient,
        lambda r: httpx.Response(
            200, content=b'{"errcode":40001}', headers={"Content-Type": "image/png"}
        ),
    ) as client:
        with pytest.raises(WeChatAPIError) as caught:
            QrCodeAPI(client).get_unlimited_qr_code("scene")
        assert caught.value.code == 40001


@pytest.mark.parametrize(
    "entry",
    [
        "express.express_by_business.add_order",
        "open_api_mgnt.clear_quota",
        "kf_mgnt.kf_message.cancel_kf_admin",
        "virtual_payment.refund_order",
        "virtual_payment.create_withdraw_order",
    ],
)
def test_mutation_timeout_sends_once(entry):
    calls = []

    def timeout(request):
        calls.append(request)
        raise httpx.ReadTimeout("connection lost", request=request)

    case = next(row for row in ROUTES if row["method"] == entry)
    kwargs = {**case["query"], **(case["body"] or {})}
    kwargs.pop("access_token", None)
    config = account_credentials(entry, kwargs)
    with mock_account(MiniAppClient, timeout, max_retries=3, **config) as client:
        with pytest.raises(WeChatTransportError):
            bind_route(client, entry)(**kwargs)
    assert len(calls) == 1


def test_subscribe_message_api_error():
    def response(request):
        assert json.loads(request.content) == {
            "touser": "user",
            "template_id": "template",
            "data": {"thing1": {"value": "包裹已发货"}},
            "lang": "zh_CN",
        }
        return httpx.Response(
            200, json={"errcode": 43101, "errmsg": "user refuse to accept the msg"}
        )

    with mock_account(MiniAppClient, response) as client:
        with pytest.raises(WeChatAPIError) as error:
            SubscribeMessageAPI(client).send_message(
                "template", "user", {"thing1": {"value": "包裹已发货"}}
            )
    assert error.value.code == 43101


def test_b2b_and_delivery_client_signatures_and_legacy_arguments():
    requests = []

    def handler(request):
        requests.append(request)
        return httpx.Response(200, json={"errcode": 0})

    with mock_account(
        MiniAppClient,
        handler,
        mch_id="1230000109",
        app_key="virtual-key",
        b2b_app_key="12345",
        delivery_secrets={"test_shop_id": "test_app_secrect"},
    ) as client:
        bills = BillAPI(client)
        bills.get_order(out_trade_no="订单1234")
        sent = requests[-1]
        assert (
            sent.url.params["pay_sig"]
            == hmac.digest(
                b"12345", b"/retail/B2b/getorder&" + sent.content, "sha256"
            ).hex()
        )
        assert json.loads(sent.content)["out_trade_no"] == "订单1234"
        bills.del_profit_sharing_account("old", "MERCHANT_ID", "123")
        assert requests[-1].url.params["pay_sig"] == "old"
        delivery = DeliverByBusinessAPI(client)
        delivery.abnormal_confirm(
            "test_shop_id", "test_shop_order_id", "w", shop_no="s"
        )
        assert (
            json.loads(requests[-1].content)["delivery_sign"]
            == "a93d8d6bae9a9483c1b1d4e8670e7f6226ec94cb"
        )
        delivery.abnormal_confirm("test_shop_id", "order", "w", "old", "s")
        assert json.loads(requests[-1].content)["delivery_sign"] == "old"
        with pytest.raises(ValueError, match="delivery secret"):
            delivery.get_local_order("unknown", "order")
    assert len(requests) == 4


def test_b2b_official_signature_vector():
    assert (
        MiniAppClient._payment_signature(
            "12345",
            b"/retail/B2b/getorder",
            b'{"mchid": "1230000109","out_trade_no": "1217752501201407033233368018"}',
        )
        == "2cb3e9fda4da9774f0c6f747bbf6c56e9045969d9921db7344fffdc945c1dc23"
    )


@pytest.mark.parametrize(
    "entry",
    [
        "user_login.check_session_key",
        "user_login.reset_user_session_key",
        "user_info.internet.get_user_encrypt_key",
    ],
)
def test_user_signature_uses_key_for_current_session(entry):
    def handler(request):
        assert (
            request.url.params["signature"]
            == hmac.digest(b"user-key", b"", "sha256").hex()
        )
        assert (
            "session_key" not in request.url.params
            and b"user-key" not in request.content
        )
        return httpx.Response(200, json={"errcode": 0})

    with mock_account(MiniAppClient, handler) as client:
        method = bind_route(client, entry)
        method("u", session_key="user-key")
        with pytest.raises(ValueError, match="session_key"):
            method("u")


def test_query_identifiers_and_plugin_action_before_http():
    bodies = []

    def handler(request):
        bodies.append(json.loads(request.content))
        return httpx.Response(200, json={"errcode": 0})

    with mock_account(MiniAppClient, handler) as client:
        query = KfManagementAPI(client).get_business
        for kwargs in (
            {},
            {"business_id": "id", "account_name": "name"},
            {"business_id": ""},
        ):
            with pytest.raises(ValidationError):
                query(**kwargs)
        query(account_name="name")
        plugin = PluginManagementAPI(client).manage_plugin
        plugin("list")
        for action in ("apply", "update", "unbind"):
            with pytest.raises(ValidationError, match="plugin_appid"):
                plugin(action)
        with pytest.raises(ValidationError, match="reason"):
            plugin("apply", "wx")
    assert bodies == [{"account_name": "name"}, {"action": "list"}]


def test_media_details_reject_non_json_success():
    with mock_account(
        MiniAppClient, lambda _: httpx.Response(200, content=b"binary")
    ) as client:
        with pytest.raises(WeChatTransportError):
            VodMediaAPI(client).get_media(12)


@pytest.mark.parametrize(
    "url",
    [
        "https://sample.tcb.qcloud.la.example.org/a",
        "http://sample.tcb.qcloud.la/a",
        "https://user@sample.tcb.qcloud.la/a",
        "https://sample.tcb.qcloud.la:8080/a",
    ],
)
def test_cloud_download_validates_every_returned_file(url):
    links = [
        {"download_url": ""},
        {"download_url": "https://sample.tcb.qcloud.la/a"},
        {"download_url": url},
    ]
    with mock_account(
        MiniAppClient, lambda _: httpx.Response(200, json={"file_list": links})
    ) as client:
        with pytest.raises(WeChatTransportError, match="download URL"):
            StorageAPI(client).get_download_tcb_file_link(
                env="env", file_list=[{"fileid": "f"}]
            )


@pytest.mark.parametrize(
    "case",
    [
        case
        for case in ROUTES
        if (case["method"].startswith("b2b.bill.") and "pay_sig" in case["query"])
        or (
            "delivery_sign" in (case["body"] or {})
            and case["method"].startswith("immediate_delivery.")
        )
    ],
    ids=lambda case: case["method"],
)
def test_all_merchant_signatures_use_wire_payload(case):
    body = case["body"]
    entry = case["method"]
    args = dict(body)
    config = account_credentials(entry, args)
    is_b2b = entry.startswith("b2b.")
    if not is_b2b:
        del args["delivery_sign"]

    def handler(request):
        sent = json.loads(request.content)
        if is_b2b:
            assert sent == body
            assert (
                request.url.params["pay_sig"]
                == hmac.digest(
                    b"merchant-key",
                    case["path"].encode() + b"&" + request.content,
                    "sha256",
                ).hex()
            )
        else:
            expected = hashlib.sha1(
                (body["shopid"] + body["shop_order_id"] + "carrier-key").encode()
            ).hexdigest()
            assert sent == {**body, "delivery_sign": expected}
        return httpx.Response(200, json={"errcode": 0})

    with mock_account(
        MiniAppClient,
        handler,
        **config,
        b2b_app_key="merchant-key",
        delivery_secrets={body.get("shopid", ""): "carrier-key"},
    ) as client:
        bind_route(client, entry)(**args)


def test_media_details_require_media_info_in_business_response():
    with mock_account(
        MiniAppClient, lambda _: httpx.Response(200, json={"unrelated": 1})
    ) as client:
        with pytest.raises(ValidationError, match="media_info"):
            VodMediaAPI(client).get_media(12)


def test_pre_add_order_fees_preserve_distinct_wire_fields():
    from wechat_sdk_python.miniapp.models.immediate_delivery.deliver_by_business import (
        PreAddOrderResponse,
    )

    wire = {"couponFee": 1.5, "couponfee": 2, "insurancefee": 3.5, "insurancfee": 4}
    response = PreAddOrderResponse.model_validate(wire)
    assert (response.coupon_fee, response.coupon_amount) == (1.5, 2)
    assert (response.insurance_fee, response.insurance_cost) == (3.5, 4)
    assert response.model_dump(exclude_unset=True) == wire


@pytest.mark.parametrize(
    "operation",
    ["bank_card_ocr", "biz_license_ocr", "driving_license_ocr", "driving_ocr"],
)
def test_ocr_accepts_remote_image_without_an_upload(operation):
    image_url = "https://example.org/receipt.jpg"

    def handler(request):
        assert request.url.params["img_url"] == image_url
        assert not request.content
        return httpx.Response(200, json={"errcode": 0})

    with mock_account(MiniAppClient, handler) as client:
        operation = getattr(OcrAPI(client), operation)
        operation(img_url=image_url)
        with pytest.raises(ValueError, match="img_url"):
            operation()


def test_media_check_callback_correlates_with_submitted_task(monkeypatch):
    timestamp = "1700000000"
    monkeypatch.setattr(
        "wechat_sdk_python.core._callback.time.time", lambda: int(timestamp)
    )
    payload = {
        "Event": "wxa_media_check",
        "trace_id": "task-id",
        "result": {"suggest": "pass"},
    }
    with mock_account(
        MiniAppClient,
        lambda _: httpx.Response(200, json={"trace_id": "task-id"}),
        callback_token="test-token",
    ) as client:
        task = SecCheckAPI(client).media_check_async(
            "https://example.org/photo.jpg", 2, 2, 1, "user"
        )
        nonce = "nonce"
        signature = hashlib.sha1(
            "".join(sorted((timestamp, nonce, "test-token"))).encode()
        ).hexdigest()
        event = client.callback.receive(
            json.dumps(payload).encode(),
            timestamp=timestamp,
            nonce=nonce,
            signature=signature,
        )
        assert event.payload["trace_id"] == task.trace_id
        assert event.payload["result"]["suggest"] == "pass"
        assert client.callback.reply(event, nonce=nonce) == b"success"


@pytest.mark.parametrize(
    "params", [{}, {"out_trade_no": "merchant-order", "order_id": "wx-order"}]
)
def test_b2b_order_requires_exactly_one_identifier(params):
    with mock_account(
        MiniAppClient, lambda _: pytest.fail("unexpected HTTP"), mch_id="shop"
    ) as client:
        with pytest.raises(ValidationError, match="二选一"):
            BillAPI(client).get_order(**params)


def test_authorize_drama_requires_recipient_and_preserves_array():
    calls = []

    def handle(request):
        calls.append(json.loads(request.content))
        assert dict(request.url.params) == {"access_token": "stored"}
        return httpx.Response(200, json={"errcode": 0})

    with mock_account(MiniAppClient, handle) as client:
        authorize = AuthorizeDramaAPI(client).authorize_drama
        with pytest.raises(ValidationError):
            authorize([10, 11])
        with pytest.raises(ValidationError):
            authorize([10], authorized="a", authorized_app_id="b")
        authorize([10, 11], authorized_app_id="target")
    assert calls == [
        {"drama_id": [10, 11], "authz_expire_time": 0, "authorized_appid": "target"}
    ]


def test_bind_transfer_account_preserves_legacy_python_name_and_wire_spelling():
    from wechat_sdk_python.miniapp.api.virtual_payment import VirtualPaymentAPI
    from wechat_sdk_python.miniapp.models.virtual_payment import (
        BindTransferAccountRequest,
        BindTransferAccoutRequest,
    )

    assert BindTransferAccountRequest is BindTransferAccoutRequest
    assert (
        VirtualPaymentAPI.bind_transfer_account
        is VirtualPaymentAPI.bind_transfer_accout
    )
    assert VirtualPaymentAPI.bind_transfer_account.__doc__.startswith(
        "接口英文名：bind_transfer_accout."
    )
