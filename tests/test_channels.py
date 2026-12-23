"""Offline request contracts for the public Channels resource tree."""

import inspect
import json
import re
from contextlib import contextmanager
from importlib import import_module
from pathlib import Path
from pkgutil import walk_packages

import httpx
import pytest
from account_contracts import bind_route, mock_account
from pydantic import ValidationError

from wechat_sdk_python.channels import ChannelsClient, api
from wechat_sdk_python.channels.api.basic import BasicAPI
from wechat_sdk_python.channels.api.leads import LeadsAPI
from wechat_sdk_python.channels.api.live_dashboard import LiveDashboardAPI
from wechat_sdk_python.channels.api.local_life.cancel import CancelAPI
from wechat_sdk_python.channels.api.local_life.funds import FundsAPI
from wechat_sdk_python.channels.api.local_life.shop import ShopAPI
from wechat_sdk_python.channels.api.local_life.useing import UseingAPI
from wechat_sdk_python.channels.api.local_life.voucher import VoucherAPI
from wechat_sdk_python.channels.api.window_product import WindowProductAPI
from wechat_sdk_python.core import BaseWeChatAPI, WeChatAPIError, WeChatTransportError

TESTS = Path(__file__).parent
ROUTES = [
    json.loads(line)
    for line in (TESTS / "fixtures/channels_routes.jsonl").read_text().splitlines()
]


def test_inventory():
    inventory = (TESTS.parent / "docs/channels-api-inventory.md").read_text()
    contracts = {}
    for line in inventory.splitlines():
        if line.startswith("### `"):
            _, group, _, filename, _ = line.split("`")
            assert filename == group.replace(".", "/") + ".py"
        elif row := re.fullmatch(
            r"\| `(\w+)` \| `(\w+)` \| `(GET|POST) (/[^`]+)` \| \[.*?\]\(([^)]+)\) \|",
            line,
        ):
            name, official, verb, path, url = row.groups()
            contracts[f"{group}.{name}"] = official, verb, path, url

    with ChannelsClient() as client:
        groups = {}
        for info in walk_packages(api.__path__, api.__name__ + "."):
            name = info.name.removeprefix(api.__name__ + ".")
            if info.ispkg or name.startswith("_"):
                continue
            for _, resource in inspect.getmembers(
                import_module(info.name), inspect.isclass
            ):
                if resource.__module__ == info.name and issubclass(
                    resource, BaseWeChatAPI
                ):
                    groups[name] = resource(client)
        methods = {
            f"{group}.{name}": inspect.getdoc(method)
            for group, resource in groups.items()
            for name, method in inspect.getmembers(resource, inspect.ismethod)
            if not name.startswith("_")
        }

    assert len(groups) == 14
    assert len(contracts) == len(ROUTES) == 49
    assert methods.keys() == contracts.keys() == {r["method"] for r in ROUTES}
    for route in ROUTES:
        method = route["method"]
        official, verb, path, url = contracts[method]
        assert (route["verb"], route["path"]) == (verb, path)
        assert methods[method].startswith(f"接口英文名：{official}.\n\n该接口用于")
        assert url in methods[method]


@pytest.mark.parametrize("route", ROUTES, ids=[r["method"] for r in ROUTES])
def test_request_and_business_error(route):
    method = route["method"]
    body = route.get("body")
    query = route.get("query", {})
    success = (
        {"access_token": "new-token", "expires_in": 7200}
        if method in {"basic.get_access_token", "basic.get_stable_access_token"}
        else {"errcode": 0, "errmsg": "ok"}
    )
    if method in {"basic.get_api_domain_ip", "basic.get_callback_ip"}:
        success["ip_list"] = ["127.0.0.1"]
    responses = iter([success, {"errcode": 40013, "errmsg": "invalid appid"}])
    attempts = []

    def handle(request):
        attempts.append(request)
        assert request.method == route["verb"]
        assert request.url.copy_with(query=None) == httpx.URL(
            "https://api.weixin.qq.com" + route["path"]
        )
        assert request.url.params == httpx.QueryParams(query)
        if body is None:
            assert request.content == b""
        else:
            assert request.headers["Content-Type"] == "application/json"
            assert json.loads(request.content) == body
        reply = next(responses, None)
        if reply is None:
            raise httpx.ReadTimeout("result unknown")
        return httpx.Response(200, json=reply)

    args = dict(body or {})
    if method.startswith("basic."):
        for credential in ("appid", "grant_type", "secret", "appsecret"):
            args.pop(credential, None)
    with mock_account(ChannelsClient, handle, max_retries=2) as client:
        call = bind_route(client, method)
        assert call(**args).model_dump(exclude_unset=True) == success
        with pytest.raises(WeChatAPIError) as exc:
            call(**args)
        assert exc.value.code == 40013
        if route["verb"] == "POST" or method == "basic.get_access_token":
            with pytest.raises(WeChatTransportError):
                call(**args)
            assert len(attempts) == 3


@contextmanager
def replay(*steps):
    """Check the order, payload and response of a multi-call workflow."""
    pending = iter(steps)

    def handle(request):
        path, body, reply = next(pending)
        assert request.url.path == path
        assert json.loads(request.content) == body
        if isinstance(reply, httpx.TransportError):
            raise reply
        return httpx.Response(200, json=reply)

    with mock_account(ChannelsClient, handle, max_retries=2) as client:
        yield client
    assert list(pending) == []


def test_live_dashboard_and_leads_pagination():
    session = {"request_id": "R", "version": 1}
    details = "/channels/leads/get_leads_info_by_request_id"
    with replay(
        (
            "/channels/livedashboard/getlivelist",
            {"ds": 20240520},
            {"live_items": [{"export_id": "L"}]},
        ),
        (
            "/channels/livedashboard/getlivedata",
            {"export_id": "L"},
            {"live_dashboard_data": {}},
        ),
        (
            "/channels/leads/get_leads_request_id",
            {"leads_component_id": "C"},
            {"item": [{"request_id": "R"}]},
        ),
        (details, session, {"last_buffer": "cursor+/="}),
        (details, {**session, "last_buffer": "cursor+/="}, {"user_data": []}),
    ) as client:
        live = LiveDashboardAPI(client).get_live_list(ds=20240520).live_items[0]
        assert LiveDashboardAPI(client).get_live_data(
            export_id=live.export_id
        ).model_dump(exclude_unset=True) == {"live_dashboard_data": {}}
        records = LeadsAPI(client).get_leads_request_id(leads_component_id="C")
        request_id = records.item[0].request_id
        get = LeadsAPI(client).get_leads_info_by_request_id
        first = get(request_id=request_id, version=1)
        assert (
            get(
                request_id=request_id, version=1, last_buffer=first.last_buffer
            ).user_data
            == []
        )


def test_product_lifecycle():
    product = {
        "product_type": 1,
        "product_name": "团购代金券",
        "category_id": "12",
        "brand_id": "34",
        "head_imgs": ["https://mmecimage.cn/p/test"],
        "code_source_type": 2,
        "attr_kv_map": {"voucher_amount": "100"},
        "skus": [{"sale_price": 9900}],
    }
    pid = {"product_id": "P"}
    sku = {**pid, "sku_id": "S"}
    get = "/channels/ec/product/locallife/get"
    stock = "/channels/ec/product/stock/update"
    with replay(
        (
            "/channels/ec/product/locallife/add",
            {**product, "verify_at_store": 1},
            {"data": {**pid, "sku_ids": ["S"]}},
        ),
        (
            get,
            {**pid, "data_type": 2},
            {"draft_data": {"audit_result": {"audit_status": 3}}},
        ),
        ("/channels/ec/voucher/codes/upload", {**sku, "codes": ["a", "b"]}, {}),
        (stock, {**sku, "diff_type": 1, "num": 2}, {}),
        (stock, {**sku, "diff_type": 2, "num": 1}, {}),
        ("/channels/ec/product/listing", pid, {}),
        (get, {**pid, "data_type": 1}, {"online_data": {"online_status": 5}}),
        ("/channels/ec/product/delisting", pid, {}),
        (get, {**pid, "data_type": 1}, {"online_data": {"online_status": 11}}),
    ) as client:
        shop = ShopAPI(client)
        voucher = VoucherAPI(client)
        item = shop.add_local_product(**product).data
        product_id = item.product_id
        sku_id = item.sku_ids[0]
        draft = shop.get_local_product(product_id=product_id, data_type=2).draft_data
        assert draft.audit_result.audit_status == 3
        voucher.upload_voucher_code(
            product_id=product_id, sku_id=sku_id, codes=["a", "b"]
        )
        voucher.update_stock(product_id=product_id, sku_id=sku_id, diff_type=1, num=2)
        voucher.update_stock(product_id=product_id, sku_id=sku_id, diff_type=2, num=1)
        shop.listing_product(product_id=product_id)
        assert (
            shop.get_local_product(product_id=product_id).online_data.online_status == 5
        )
        shop.delisting_product(product_id=product_id)
        assert (
            shop.get_local_product(product_id=product_id).online_data.online_status
            == 11
        )


def test_voucher_status_before_retry_and_reversal():
    redemption = {
        "encrypted_codes": ["qr"],
        "consume_request_no": "original",
        "consume_channel": 2,
    }
    consume = "/channels/ec/voucher/consume"
    reversal = {
        "revoke_request_no": "reverse",
        "reovke_vouchers": [{"encrypted_code": "qr"}],
    }
    with replay(
        (consume, redemption, httpx.ReadTimeout("result unknown")),
        (
            "/channels/ec/voucher/get",
            {"encrypted_code": "qr"},
            {"voucher": {"status": 1}},
        ),
        (consume, redemption, {"errcode": 0}),
        ("/channels/ec/voucher/revoke", reversal, {"errcode": 0}),
    ) as client:
        voucher_api = UseingAPI(client)
        with pytest.raises(WeChatTransportError):
            voucher_api.consume_voucher(**redemption)
        assert voucher_api.get_voucher(encrypted_code="qr").voucher.status == 1
        voucher_api.consume_voucher(**redemption)
        CancelAPI(client).withdraw_consume(**reversal)


def test_bill_and_funds_cursors():
    bill = {"product_id": "P", "bill_date": "2024-05-20", "page_size": 1}
    bills = "/channels/ec/voucher/get_bill_list"
    flows = "/channels/ec/funds/getfundsflowlist"
    with replay(
        (bills, {**bill, "page_ctx": ""}, {"page_ctx": "b2"}),
        (bills, {**bill, "page_ctx": "b2"}, {"bill_list": []}),
        (flows, {"page_size": 1}, {"next_key": "f2"}),
        (flows, {"page_size": 1, "next_key": "f2"}, {"flow_ids": []}),
    ) as client:
        funds_api = FundsAPI(client)
        page = funds_api.get_voucher_bill_list(**bill, page_ctx="")
        assert (
            funds_api.get_voucher_bill_list(**bill, page_ctx=page.page_ctx).bill_list
            == []
        )
        page = funds_api.get_funds_flow_list(page_size=1)
        assert (
            funds_api.get_funds_flow_list(page_size=1, next_key=page.next_key).flow_ids
            == []
        )


@pytest.mark.parametrize(
    "method, args",
    [
        ("get_api_quota", {"cgi_path": "/cgi-bin/token"}),
        ("clear_quota", {}),
        ("get_rid_info", {"rid": "R"}),
    ],
)
def test_encrypted_basic_request_requires_signed_response(method, args):
    from cryptography.hazmat.primitives.asymmetric import rsa

    from wechat_sdk_python.channels import APIEncryption

    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    config = APIEncryption("app", "serial", b"x" * 32, key, {})

    def handler(request):
        assert request.headers["Wechatmp-AppId"] == "app"
        assert request.headers["Wechatmp-Signature"]
        assert set(json.loads(request.content)) == {"iv", "data", "authtag"}
        assert dict(request.url.params) == {"access_token": "stored"}
        return httpx.Response(200, json={"errcode": 0})

    with mock_account(ChannelsClient, handler, encryption=config) as client:
        with pytest.raises(
            WeChatTransportError, match="Invalid encrypted WeChat response"
        ):
            getattr(BasicAPI(client), method)(**args)


@pytest.mark.parametrize(
    "products",
    [
        [],
        [{"product_id": "100234056"}],
        [{"product_id": "1"}, {"out_product_id": "2"}],
        {"product_id": "3"},
    ],
)
def test_window_list_normalizes_documented_products(products):
    with mock_account(
        ChannelsClient, lambda _: httpx.Response(200, json={"products": products})
    ) as client:
        result = WindowProductAPI(client).get_window_product_list(page_size=2)
        expected = products if isinstance(products, list) else [products]
        assert result.model_dump(exclude_unset=True)["products"] == expected


def test_window_list_rejects_malformed_products():
    with mock_account(
        ChannelsClient, lambda _: httpx.Response(200, json={"products": "invalid"})
    ) as client:
        with pytest.raises(ValidationError, match="products"):
            WindowProductAPI(client).get_window_product_list(page_size=2)
