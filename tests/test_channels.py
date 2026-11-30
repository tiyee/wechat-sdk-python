"""Offline request contracts for the public Channels resource tree."""

import inspect
import json
import re
from contextlib import contextmanager
from operator import attrgetter
from pathlib import Path

import httpx
import pytest
from account_contracts import mock_account

from wechat_sdk.channels import ChannelsClient
from wechat_sdk.core import BaseWeChatAPI, WeChatAPIError, WeChatTransportError

TESTS = Path(__file__).parent
ROUTES = [
    json.loads(line)
    for line in (TESTS / "fixtures/channels_routes.jsonl").read_text().splitlines()
]


def test_inventory():
    plan = (TESTS.parent / "docs/channels-development-plan.md").read_text()
    contracts = {}
    for line in plan.splitlines():
        if line.startswith("### `"):
            group = line.split("`")[1].removesuffix(".py").replace("/", ".")
        elif row := re.fullmatch(
            r"\| `(\w+)` \| `(\w+)` \| `(GET|POST) (/[^`]+)` \| \[.*?\]\(([^)]+)\) \|",
            line,
        ):
            name, official, verb, path, url = row.groups()
            contracts[f"{group}.{name}"] = official, verb, path, url

    with ChannelsClient() as client:
        groups = {
            name: resource
            for name, resource in vars(client).items()
            if isinstance(resource, BaseWeChatAPI)
        }
        groups.update(
            (f"locallife.{name}", resource)
            for name, resource in vars(client.locallife).items()
        )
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
        assert methods[method].startswith(f"接口英文名：{official}\n\n该接口用于")
        assert url in methods[method]


@pytest.mark.parametrize("route", ROUTES, ids=[r["method"] for r in ROUTES])
def test_request_and_business_error(route):
    method = route["method"]
    body = route.get("body")
    query = route.get("query", {})
    success = (
        {"access_token": "new-token", "expires_in": 7200}
        if method in {"basic.getaccesstoken", "basic.getstableaccesstoken"}
        else {"errcode": 0, "errmsg": "ok"}
    )
    if method in {"basic.getapidomainip", "basic.getcallbackip"}:
        success["ip_list"] = ["127.0.0.1"]
    responses = iter([success, {"errcode": 40013, "errmsg": "invalid appid"}])
    attempts = []

    def handle(request):
        attempts.append(request)
        assert request.method == route["verb"]
        assert request.url.copy_with(query=None) == httpx.URL(
            "https://api.weixin.qq.com" + route["path"]
        )
        # Compass query authentication is pending verification with a live account.
        if not method.startswith("compass."):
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
        call = attrgetter(method)(client)
        assert call(**args).model_dump(exclude_unset=True) == success
        with pytest.raises(WeChatAPIError) as exc:
            call(**args)
        assert exc.value.code == 40013
        if route["verb"] == "POST" or method == "basic.getaccesstoken":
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
        live = client.livedashboard.getlivelist(ds=20240520).live_items[0]
        assert client.livedashboard.getlivedata(export_id=live.export_id).model_dump(
            exclude_unset=True
        ) == {"live_dashboard_data": {}}
        records = client.leads.getleadsrequestid(leads_component_id="C")
        request_id = records.item[0].request_id
        get = client.leads.getleadsinfobyrequestid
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
        shop = client.locallife.shop
        voucher = client.locallife.voucher
        item = shop.addlocalproduct(**product).data
        product_id = item.product_id
        sku_id = item.sku_ids[0]
        draft = shop.getlocalproduct(product_id=product_id, data_type=2).draft_data
        assert draft.audit_result.audit_status == 3
        voucher.uploadvouchercode(
            product_id=product_id, sku_id=sku_id, codes=["a", "b"]
        )
        voucher.updatestock(product_id=product_id, sku_id=sku_id, diff_type=1, num=2)
        voucher.updatestock(product_id=product_id, sku_id=sku_id, diff_type=2, num=1)
        shop.listingproduct(product_id=product_id)
        assert (
            shop.getlocalproduct(product_id=product_id).online_data.online_status == 5
        )
        shop.delistingproduct(product_id=product_id)
        assert (
            shop.getlocalproduct(product_id=product_id).online_data.online_status == 11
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
        api = client.locallife.useing
        with pytest.raises(WeChatTransportError):
            api.consumevoucher(**redemption)
        assert api.getvoucher(encrypted_code="qr").voucher.status == 1
        api.consumevoucher(**redemption)
        client.locallife.cancel.withdrawconsume(**reversal)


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
        api = client.locallife.funds
        page = api.getvoucherbilllist(**bill, page_ctx="")
        assert api.getvoucherbilllist(**bill, page_ctx=page.page_ctx).bill_list == []
        page = api.getfundsflowlist(page_size=1)
        assert api.getfundsflowlist(page_size=1, next_key=page.next_key).flow_ids == []


@pytest.mark.parametrize(
    "method, args",
    [
        ("getapiquota", {"cgi_path": "/cgi-bin/token"}),
        ("clearquota", {}),
        ("getridinfo", {"rid": "R"}),
    ],
)
def test_encrypted_basic_request_requires_signed_response(method, args):
    from cryptography.hazmat.primitives.asymmetric import rsa

    from wechat_sdk.channels import APIEncryption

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
            getattr(client.basic, method)(**args)
