import json
from inspect import signature
from io import BytesIO

import httpx
import pytest
from account_contracts import bind_route, mock_account
from pydantic import ValidationError

from wechat_sdk_python.miniapp import MiniAppClient
from wechat_sdk_python.miniapp.api.mini_drama import MiniDramaAPI
from wechat_sdk_python.miniapp.api.transaction_guarantee import TransactionGuaranteeAPI
from wechat_sdk_python.miniapp.models.mini_drama.audit_drama import AuditDramaRequest
from wechat_sdk_python.miniapp.models.novel.business import ListBookRequest
from wechat_sdk_python.miniapp.models.qr_code_link.qr_code import (
    GetUnlimitedQRCodeRequest,
)
from wechat_sdk_python.official_account import OfficialAccountClient
from wechat_sdk_python.official_account.api.open_poc import OpenPoc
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
        send = bind_route(client, resource).send_custom_message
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
        query = MiniDramaAPI(
            client
        ).authorize_copyright.get_copyright_authorization_list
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
        upload = OpenPoc(client).ai.add_voice_to_reco_for_text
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
        get = TransactionGuaranteeAPI(client).comment.get_comment_info
        for params in ({"comment_id": "c"}, {"commentId": "c"}):
            result = get(**params)
            assert result.process_info.action_list[0].update_time == 7
            assert result.processInfo.commentId == result.process_info.comment_id == "c"
            assert result.model_dump(exclude_unset=True) == payload

    assert query_ids == ["c", "c"]
