import asyncio
import json
from inspect import signature
from io import BytesIO

import httpx
import pytest
from account_contracts import bind_resource, mock_account
from pydantic import ValidationError

from wechat_sdk_python.miniapp import MiniAppClient
from wechat_sdk_python.miniapp.api.mini_drama.authorize_copyright import (
    AuthorizeCopyrightAPI,
)
from wechat_sdk_python.miniapp.api.transaction_guarantee.comment import CommentAPI
from wechat_sdk_python.miniapp.models.mini_drama.audit_drama import AuditDramaRequest
from wechat_sdk_python.miniapp.models.novel.business import ListBookRequest
from wechat_sdk_python.miniapp.models.qr_code_link.qr_code import (
    GetUnlimitedQRCodeRequest,
)
from wechat_sdk_python.official_account import OfficialAccountClient
from wechat_sdk_python.official_account.api.open_poc.ai import AIAPI
from wechat_sdk_python.official_account.models.user_manage.user_info import (
    UpdateRemarkRequest,
)
from wechat_sdk_python.store.models.shop.channels_shop_order import (
    PullShopUserBookingListRequest,
)
from wechat_sdk_python.store.models.shop.league.item import (
    BatchAddHeadSupplierItemRequest,
)
from wechat_sdk_python.store.models.shop.platform_kf import GetMchTicketListRequest
from wechat_sdk_python.work import WorkClient
from wechat_sdk_python.work.aio_api.department import (
    DepartmentAPI as AsyncDepartmentAPI,
)
from wechat_sdk_python.work.api.department import DepartmentAPI


@pytest.mark.parametrize(
    "field", ["head_supplier_app_id", "headsupplier_app_id", "headsupplier_appid"]
)
def test_head_supplier_request_accepts_previous_names_and_uses_wire_key(field):
    request = BatchAddHeadSupplierItemRequest(**{field: "merchant"}, list=[])
    assert request.head_supplier_app_id == "merchant"
    request.headsupplier_app_id = "updated"
    assert request.head_supplier_app_id == request.headsupplier_app_id == "updated"
    assert request.to_payload() == {"headsupplier_appid": "updated", "list": []}


@pytest.mark.parametrize(
    "client_type,resource",
    [
        (MiniAppClient, "kf_mgnt.kf_message"),
        (OfficialAccountClient, "customer.message"),
    ],
)
def test_custom_message_keywords_use_original_wire_fields(client_type, resource):
    def handle(request):
        assert json.loads(request.content) == {
            "touser": "recipient",
            "msgtype": "wxcard",
            "wxcard": {"card_id": "card"},
        }
        return httpx.Response(200, json={"errcode": 0})

    with mock_account(client_type, handle) as client:
        send = bind_resource(client, resource).send_custom_message
        assert {"to_user", "msg_type", "wx_card"} <= signature(send).parameters.keys()
        send(to_user="recipient", msg_type="wxcard", wx_card={"card_id": "card"})
        send(touser="recipient", msgtype="wxcard", wxcard={"card_id": "card"})
        with pytest.raises(TypeError, match="to_user"):
            send(to_user="recipient", touser="other", msg_type="text")


def test_copyright_pagination_defaults_and_limits_before_http():
    sent = []

    def record(request):
        sent.append(json.loads(request.content))
        return httpx.Response(200, json={"errcode": 0})

    with mock_account(MiniAppClient, record) as client:
        query = AuthorizeCopyrightAPI(client).get_copyright_authorization_list
        query()
        query(authorization_type=1, limit=1000)
        query(limit=None)
        with pytest.raises(ValidationError, match="limit"):
            query(limit=1001)
    assert sent == [
        {"authorization_type": 0, "limit": 100},
        {"authorization_type": 1, "limit": 1000},
        {"authorization_type": 0},
    ]


def test_qr_defaults_and_width_bounds():
    first = GetUnlimitedQRCodeRequest(scene="a")
    assert first.width == 430 and first.check_path is True and first.auto_color is False
    first.line_color["r"] = 255
    assert GetUnlimitedQRCodeRequest(scene="b").line_color == {"r": 0, "g": 0, "b": 0}
    for width in (280, 1280):
        assert GetUnlimitedQRCodeRequest(scene="a", width=width).width == width
    for width in (279, 1281):
        with pytest.raises(ValidationError, match="width"):
            GetUnlimitedQRCodeRequest(scene="a", width=width)


def test_utf8_byte_limit_and_nested_list_limit():
    UpdateRemarkRequest(openid="u", remark="中" * 9 + "ab")
    with pytest.raises(ValidationError, match="remark"):
        UpdateRemarkRequest(openid="u", remark="中" * 10)
    materials = {"proof_of_production": ["id"] * 10}
    assert (
        AuditDramaRequest(description="剧", copyright=materials).copyright == materials
    )
    with pytest.raises(ValidationError, match="proof_of_production"):
        AuditDramaRequest(
            description="剧", copyright={"proof_of_production": ["id"] * 11}
        )


def test_nested_pagination_preserves_extensions_and_checks_limit():
    times = {"start_time": 0, "end_time": 7 * 24 * 3600}
    args = dict(time_range_order_create=times, time_range_booking_predict=times)
    page = {"cursor": "next", "extension": None}
    data = PullShopUserBookingListRequest(page_info=page, **args).to_payload()
    assert data["page_info"] == {**page, "limit": 20}
    assert "limit" not in page
    explicit_null = PullShopUserBookingListRequest(page_info={"limit": None}, **args)
    assert explicit_null.to_payload()["page_info"] == {"limit": None}
    with pytest.raises(ValidationError, match="limit"):
        PullShopUserBookingListRequest(page_info={"limit": 101}, **args)


def test_cursor_and_recommended_page_size():
    assert ListBookRequest().to_payload() == {"offset": 0}
    assert ListBookRequest(last_id=7).to_payload() == {"last_id": 7}
    assert GetMchTicketListRequest().limit == 10
    assert GetMchTicketListRequest(limit=51).limit == 51


def test_voice_upload_accepts_one_mib_and_rejects_one_byte_over():
    sent = []

    def record(request):
        sent.append(request.url.path)
        return httpx.Response(200, json={"errcode": 0})

    with mock_account(OfficialAccountClient, record) as client:
        upload = AIAPI(client).add_voice_to_reco_for_text
        upload("mp3", "id", BytesIO(b"a" * (1024 * 1024)))
        stream = BytesIO(b"a" * (1024 * 1024 + 1))
        with pytest.raises(ValueError, match="1048576"):
            upload("mp3", "id", stream)
        assert not stream.closed
    assert sent == ["/cgi-bin/media/voice/addvoicetorecofortext"]


def test_miniapp_comment_uses_snake_case_for_query_and_nested_response():
    query_ids = []
    payload = {"processInfo": {"commentId": "c", "actionList": [{"updateTime": 7}]}}

    def respond(request):
        query_ids.append(request.url.params["commentId"])
        assert "comment_id" not in request.url.params
        return httpx.Response(200, json=payload)

    with mock_account(MiniAppClient, respond) as client:
        get = CommentAPI(client).get_comment_info
        for params in ({"comment_id": "c"}, {"commentId": "c"}):
            result = get(**params)
            assert result.process_info.action_list[0].update_time == 7
            assert result.processInfo.commentId == result.process_info.comment_id == "c"
            assert result.model_dump(exclude_unset=True) == payload

    assert query_ids == ["c", "c"]


@pytest.mark.parametrize("api_type", [DepartmentAPI, AsyncDepartmentAPI])
def test_department_validates_query_body_and_json_extensions_before_http(api_type):
    def unexpected(request):
        pytest.fail(f"Unexpected HTTP request to {request.url.path}")

    async def exercise():
        transport = httpx.MockTransport(unexpected)
        with httpx.Client(transport=transport) as http:
            async with httpx.AsyncClient(transport=transport) as async_http:
                async with WorkClient(
                    app_id="corp",
                    secret_id="secret",
                    http_client=http,
                    async_http_client=async_http,
                ) as client:
                    api = api_type(client)
                    for call, kwargs, field in (
                        (api.get, {"id": "1"}, "department_id"),
                        (api.create, {"name": "研发", "parent_id": True}, "parentid"),
                        (
                            api.create,
                            {"name": "研发", "parentid": 1, "order": "2"},
                            "order",
                        ),
                        (
                            api.update,
                            {"id": 1, "extension": {"invalid": object()}},
                            "invalid",
                        ),
                    ):
                        with pytest.raises(ValidationError, match=field):
                            result = call(**kwargs)
                            if api_type is AsyncDepartmentAPI:
                                await result

    asyncio.run(exercise())


@pytest.mark.parametrize("async_api", [False, True], ids=["sync", "async"])
def test_advertising_report_rejects_invalid_dates_before_http(async_api):
    from wechat_sdk_python.miniapp.aio_api.ad import AdAPI as AsyncAdAPI
    from wechat_sdk_python.miniapp.api.ad import AdAPI

    def unexpected(request):
        pytest.fail(f"Unexpected HTTP request to {request.url.path}")

    with mock_account(MiniAppClient, unexpected) as client:
        api = (AsyncAdAPI if async_api else AdAPI)(client)
        with pytest.raises(ValidationError, match="start_date"):
            result = api.get_user_action_set_reports(
                1, date_range={"start_date": "2026-02-30", "end_date": "2026-03-01"}
            )
            if async_api:
                asyncio.run(result)


def test_refund_requires_integer_amount_and_preserves_funding_account_wire_key():
    from wechat_sdk_python.pay.models.refund.domestic.refunds import CreateRefundRequest

    args = {"out_trade_no": "order", "out_refund_no": "refund"}
    amount = {
        "refund": 1,
        "total": 3,
        "currency": "CNY",
        "from": [{"account": "AVAILABLE", "amount": 1}],
    }
    assert CreateRefundRequest(**args, amount=amount).to_payload()["amount"] == amount
    for invalid, field in [
        ({}, "refund"),
        ({**amount, "refund": "1"}, "refund"),
        ({**amount, "currency": "USD"}, "currency"),
        ({**amount, "from": [{}]}, "account"),
    ]:
        with pytest.raises(ValidationError, match=field):
            CreateRefundRequest(**args, amount=invalid)


def test_partnership_query_validates_nested_filter_before_json_encoding():
    from wechat_sdk_python.pay.models.marketing.partnerships import (
        GetPartnershipsParams,
    )

    auth = {"business_type": "FAVOR_STOCK", "stock_id": "stock"}
    partner = {"type": "APPID", "appid": "wx", "extension": None}
    query = GetPartnershipsParams(partner=partner, authorized_data=auth).to_payload()
    assert json.loads(query["partner"]) == partner
    assert json.loads(query["authorized_data"]) == auth
    for invalid, field in [
        ({"type": "MERCHANT", "appid": "wx"}, "merchant_id"),
        ({"type": "APPID", "appid": object()}, "appid"),
    ]:
        with pytest.raises(ValidationError, match=field):
            GetPartnershipsParams(partner=invalid, authorized_data=auth)


def test_customer_service_upload_validates_form_and_binary_stream():
    from io import StringIO

    from wechat_sdk_python.store import StoreClient
    from wechat_sdk_python.store.api.shop.kf import KfAPI

    def unexpected(request):
        pytest.fail(f"Unexpected HTTP request to {request.url.path}")

    with mock_account(StoreClient, unexpected) as client:
        upload = KfAPI(client).cos_upload
        with pytest.raises(ValidationError, match="msg_type"):
            upload(file=BytesIO(b"data"), open_id="user", msg_type="audio")
        with pytest.raises(ValidationError, match="file"):
            upload(file=StringIO("data"), open_id="user", msg_type="image")


def test_we_drive_validates_pagination_before_http():
    from wechat_sdk_python.work.api.we_drive.we_drive import WeDriveAPI

    def unexpected(request):
        pytest.fail(f"Unexpected HTTP request to {request.url.path}")

    with mock_account(WorkClient, unexpected) as client:
        query = WeDriveAPI(client).file_list
        for limit in ("1", True, 1001):
            with pytest.raises(ValidationError, match="limit"):
                query(
                    space_id="space",
                    father_id="folder",
                    sort_type=1,
                    start=0,
                    limit=limit,
                )


def test_request_fields_never_fall_back_to_unchecked_python_objects():
    from importlib import import_module
    from pkgutil import walk_packages
    from typing import Any, Dict, List, get_args, get_origin

    from typing_extensions import get_type_hints, is_typeddict

    import wechat_sdk_python
    from wechat_sdk_python.core.models import BaseRequest

    def check(annotation, path):
        assert annotation not in (Any, dict, list, Dict, List), path
        if is_typeddict(annotation):
            for name, hint in get_type_hints(annotation).items():
                check(hint, f"{path}.{name}")
        elif get_origin(annotation) is not None:
            for hint in get_args(annotation):
                check(hint, path)

    for info in walk_packages(wechat_sdk_python.__path__, "wechat_sdk_python."):
        if "models" not in info.name.split("."):
            continue
        for model in vars(import_module(info.name)).values():
            if not isinstance(model, type) or model.__module__ != info.name:
                continue
            if issubclass(model, BaseRequest):
                for name, field in model.model_fields.items():
                    check(field.annotation, f"{model.__name__}.{name}")
            elif is_typeddict(model) and model.__name__.endswith("Body"):
                check(model, model.__name__)


def test_work_miniapp_payment_requires_the_documented_amount():
    from wechat_sdk_python.work.api.mini_app_pay import MiniAppPayAPI

    def unexpected(request):
        pytest.fail(f"Unexpected HTTP request to {request.url.path}")

    with mock_account(WorkClient, unexpected) as client:
        create = MiniAppPayAPI(client).create_order
        order = dict(
            app_id="wx",
            mch_id="merchant",
            out_trade_no="order001",
            description="product",
            payer={"openid": "user"},
        )
        for amount, field in [
            ({"total": "1", "currency": "CNY"}, "total"),
            ({"total": 1}, "currency"),
        ]:
            with pytest.raises(ValidationError, match=field):
                create(**order, amount=amount)
