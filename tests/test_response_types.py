"""公开接口在协议处理完成后返回声明的模型。"""

import ast
from importlib import import_module
from inspect import getmembers, isclass, isfunction
from pathlib import Path
from pkgutil import walk_packages
from typing import get_args

import httpx
import pytest
from account_contracts import mock_account
from pydantic import BaseModel, TypeAdapter, ValidationError
from typing_extensions import get_type_hints

import wechat_sdk_python
from wechat_sdk_python.channels.api.live_dashboard import LiveDashboardAPI
from wechat_sdk_python.core.models import (
    AccessTokenResponse,
    BaseResponse,
    EmptyResponse,
    StatusResponse,
)
from wechat_sdk_python.core.responses import response_parser
from wechat_sdk_python.miniapp import MiniAppClient
from wechat_sdk_python.miniapp.api.ad import AdAPI
from wechat_sdk_python.miniapp.api.user_login import UserLoginAPI
from wechat_sdk_python.miniapp.models.ad import AdvertisingResponse
from wechat_sdk_python.miniapp.models.user_login import Code2SessionResponse
from wechat_sdk_python.official_account import OfficialAccountClient
from wechat_sdk_python.official_account.api.base import BaseAPI
from wechat_sdk_python.official_account.api.material.temporary import TemporaryAPI
from wechat_sdk_python.official_account.api.web_dev import WebDev
from wechat_sdk_python.official_account.models.custom_menu import (
    GetMenuMenuButton,
    GetMenuMenuButtonSubButton,
)
from wechat_sdk_python.pay.api.transactions import TransactionsAPI
from wechat_sdk_python.pay.api.transactions.requests import GoodsDetail
from wechat_sdk_python.pay.models.merchant_service.complaints_v2 import (
    GetComplaintsParams,
)
from wechat_sdk_python.pay.v2.models.order_query import GetOrderResponse
from wechat_sdk_python.store import StoreClient
from wechat_sdk_python.store.api.shop import Shop
from wechat_sdk_python.store.exceptions import StoreSystemError


def test_endpoint_docstrings_match_the_declared_types():
    for path in Path(wechat_sdk_python.__file__).parent.rglob("*.py"):
        source = path.read_text(encoding="utf-8")
        if "接口英文名：" not in source:
            continue
        for method in ast.walk(ast.parse(source)):
            if not isinstance(method, ast.FunctionDef):
                continue
            doc = ast.get_docstring(method) or ""
            if not doc.startswith("接口英文名："):
                continue
            args = method.args
            parameters = [
                *args.posonlyargs,
                *args.args,
                args.vararg,
                *args.kwonlyargs,
                args.kwarg,
            ]
            expected = {
                f":type {arg.arg}: {ast.unparse(arg.annotation)}"
                for arg in parameters
                if arg and arg.arg != "self"
            }
            expected.add(f":rtype: {ast.unparse(method.returns)}")
            documented = {
                line
                for line in doc.splitlines()
                if line.startswith((":type ", ":rtype:"))
            }
            assert documented == expected, (path, method.name)
            descriptions = {
                line.partition(": ")[0]
                for line in doc.splitlines()
                if line.startswith(":param ") and line.partition(": ")[2].strip()
            }
            assert descriptions == {
                f":param {arg.arg}" for arg in parameters if arg and arg.arg != "self"
            }, (path, method.name)


def test_login_required_fields_and_extra_data():
    login = get_type_hints(UserLoginAPI.code2_session)["return"]
    assert login is Code2SessionResponse
    parse = response_parser(Code2SessionResponse)
    with pytest.raises(ValidationError, match="session_key"):
        parse({"openid": "user"})
    payload = {"openid": "user", "session_key": "key", "new_field": 0}
    session = parse(payload)
    assert session.openid == "user" and session.unionid is None
    assert session.model_dump(exclude_unset=True) == payload
    assert (
        get_type_hints(BaseAPI.get_stable_access_token)["return"] is AccessTokenResponse
    )


@pytest.mark.parametrize(
    "status", [{"errcode": 0}, {"errmsg": "ok"}, {"errcode": "0", "errmsg": "ok"}]
)
def test_login_success_status_requires_business_fields(status):
    with mock_account(
        MiniAppClient, lambda _: httpx.Response(200, json=status)
    ) as client:
        with pytest.raises(ValidationError, match="session_key"):
            UserLoginAPI(client).code2_session("code")


def test_business_fields_select_login_model_even_with_success_code():
    parse = response_parser(Code2SessionResponse)
    payload = {"errcode": 0, "errmsg": "ok", "openid": "user", "session_key": "key"}
    result = parse(payload)
    assert type(result) is Code2SessionResponse
    assert result.model_dump(exclude_unset=True) == payload
    assert "errcode" not in Code2SessionResponse.model_fields
    assert not isinstance(result, StatusResponse)
    for incomplete in ({}, {"errcode": 0, "openid": "user"}):
        with pytest.raises(ValidationError, match="session_key"):
            parse(incomplete)


def test_status_only_reply_cannot_bypass_oauth_or_download_url_validation(monkeypatch):
    def status_reply(_):
        return httpx.Response(200, json={"errcode": 0})

    with mock_account(OfficialAccountClient, status_reply) as client:
        monkeypatch.setattr(
            client,
            "_store_oauth_token",
            lambda *_: pytest.fail("unexpected OAuth token"),
        )
        with pytest.raises(ValidationError, match="access_token"):
            WebDev(client).access.sns_access_token("code")
    with mock_account(StoreClient, status_reply) as client:
        with pytest.raises(StoreSystemError, match="download URL"):
            Shop(client).mini_and_store.basic.get_download_url(
                openid="buyer", order_id="O1"
            )


def test_all_model_fields_publish_descriptions_in_json_schema():
    for info in walk_packages(wechat_sdk_python.__path__, "wechat_sdk_python."):
        if "models" not in info.name.split("."):
            continue
        for _, model in getmembers(import_module(info.name), isclass):
            if model.__module__ != info.name or not issubclass(model, BaseModel):
                continue
            properties = model.model_json_schema()["properties"]
            for name, field in model.model_fields.items():
                assert properties[field.alias or name].get("description"), (model, name)


def test_goods_detail_schema_and_validation_agree():
    adapter = TypeAdapter(GoodsDetail)
    item = {"merchant_goods_id": "A_1-2", "quantity": 1, "unit_price": 0}
    assert adapter.validate_python(item) == item
    fields = adapter.json_schema()["properties"]
    assert all(field["description"] for field in fields.values())
    assert fields["merchant_goods_id"]["maxLength"] == 32
    assert fields["unit_price"]["minimum"] == 0
    for invalid in ("", "A" * 33, "带空格 A"):
        with pytest.raises(ValidationError, match="merchant_goods_id"):
            adapter.validate_python({**item, "merchant_goods_id": invalid})


def test_menu_titles_use_utf8_byte_limits():
    assert GetMenuMenuButton(name="菜" * 5 + "A").name == "菜" * 5 + "A"
    with pytest.raises(ValidationError, match="16"):
        GetMenuMenuButton(name="菜" * 6)
    assert GetMenuMenuButtonSubButton(name="菜" * 20).name == "菜" * 20
    with pytest.raises(ValidationError, match="60"):
        GetMenuMenuButtonSubButton(name="菜" * 21)


def test_complaint_query_checks_limits_and_calendar_dates():
    query = {"begin_date": "2024-02-29", "end_date": "2024-03-30", "limit": 50}
    assert (
        GetComplaintsParams(**query).model_dump(exclude_none=True)["begin_date"]
        == "2024-02-29"
    )
    for overrides in (
        {"limit": 0},
        {"limit": 51},
        {"begin_date": "2025-02-29"},
        {"end_date": "2024-02-28"},
        {"end_date": "2024-03-31"},
    ):
        with pytest.raises(ValidationError):
            GetComplaintsParams(**{**query, **overrides})


def test_download_and_nested_live_records():
    binary, video = get_args(get_type_hints(TemporaryAPI.get_media)["return"])
    assert binary is bytes
    assert video.model_validate({"video_url": "url"}).video_url == "url"
    response = get_type_hints(LiveDashboardAPI.get_live_list)["return"]
    record = response.model_validate(
        {"live_items": [{"export_id": "id", "create_time": 12}]}
    ).live_items[0]
    assert record.export_id == "id" and record.create_time == 12


def test_payment_xml_json_and_empty_results():
    assert get_type_hints(TransactionsAPI.close_order)["return"] is EmptyResponse
    assert EmptyResponse().model_dump() == {}
    order = GetOrderResponse.model_validate(
        {
            "return_code": "SUCCESS",
            "result_code": "SUCCESS",
            "return_msg": "OK",
            "appid": "app",
            "mch_id": "merchant",
            "nonce_str": "nonce",
            "sign": "verified",
            "trade_state": "NOTPAY",
            "out_trade_no": "order001",
            "total_fee": "125",
            "coupon_fee_0": "10",
        }
    )
    assert order.total_fee == "125"
    assert order.model_dump(exclude_unset=True)["coupon_fee_0"] == "10"


@pytest.mark.parametrize("code", [42, ""])
def test_invalid_login_argument_precedes_network(code):
    with mock_account(
        MiniAppClient, lambda _: pytest.fail("unexpected HTTP request")
    ) as client:
        with pytest.raises(ValidationError):
            UserLoginAPI(client).code2_session(code)


def test_login_reply_is_validated_after_wechat_error_check():
    reply = httpx.Response(200, json={"openid": "user"})
    with mock_account(MiniAppClient, lambda _: reply) as client:
        with pytest.raises(ValidationError, match="session_key"):
            UserLoginAPI(client).code2_session("code")


def test_each_resource_exports_its_response_models_at_the_matching_path():
    for info in walk_packages(wechat_sdk_python.__path__, "wechat_sdk_python."):
        path = info.name.split(".")
        group = next(
            (i for i, name in enumerate(path) if name in {"api", "aio_api", "models"}),
            None,
        )
        if group is None or path[group] == "models":
            continue
        module = import_module(info.name)
        path[group] = "models"
        for _, resource in getmembers(module, isclass):
            if resource.__module__ != info.name:
                continue
            for _, method in getmembers(resource, isfunction):
                if not (method.__doc__ or "").startswith("接口英文名："):
                    continue
                result = get_type_hints(method)["return"]
                description = next(
                    line
                    for line in method.__doc__.splitlines()
                    if line.lstrip().startswith(":returns:")
                )
                for model in get_args(result) or (result,):
                    if isclass(model) and issubclass(model, BaseResponse):
                        assert model.__name__ in description, method.__qualname__
                        assert "models" in model.__module__.split(".")
                        assert (
                            getattr(import_module(".".join(path)), model.__name__)
                            is model
                        )


def test_advertising_returns_the_model_produced_by_the_client(monkeypatch):
    processed = []
    reply = {"ret": 0, "data": {"user_action_set_id": 123}}
    with mock_account(
        MiniAppClient, lambda _: httpx.Response(200, json=reply)
    ) as client:
        handle_result = client._handle_result

        def capture(*args, **kwargs):
            result = handle_result(*args, **kwargs)
            processed.append(result)
            return result

        monkeypatch.setattr(client, "_handle_result", capture)
        result = AdAPI(client).add_user_action_set("WEB", "test")

    assert isinstance(result, AdvertisingResponse)
    assert result.data == reply["data"]
    (client_result,) = processed
    assert client_result is result
