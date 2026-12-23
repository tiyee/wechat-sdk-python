"""Offline contracts for the four WeChat Store role directories."""

import inspect
import json
import re
from collections import Counter
from io import BytesIO
from pathlib import Path
from pkgutil import walk_packages

import httpx
import pytest
from account_contracts import (
    PNG,
    bind_resource,
    bind_route,
    mock_account,
    parts,
    response_data,
)
from pydantic import ValidationError

from wechat_sdk_python.core import WeChatAPIError, WeChatTransportError
from wechat_sdk_python.store import StoreClient, api
from wechat_sdk_python.store.api.league_head_supplier.open_talent.get_shop import (
    GetShopAPI,
)
from wechat_sdk_python.store.api.league_head_supplier.open_talent.window import (
    WindowAPI as OpenTalentWindowAPI,
)
from wechat_sdk_python.store.api.league_head_supplier.order import (
    OrderAPI as LeagueHeadSupplierOrderAPI,
)
from wechat_sdk_python.store.api.league_head_supplier.sharer.get_shop import (
    GetShopAPI as SharerGetShopAPI,
)
from wechat_sdk_python.store.api.shop.api_mgnt.common import CommonAPI
from wechat_sdk_python.store.api.shop.api_mgnt.resource import ResourceAPI
from wechat_sdk_python.store.api.shop.channels_shop_category import (
    ChannelsShopCategoryAPI,
)
from wechat_sdk_python.store.api.shop.channels_shop_order import ChannelsShopOrderAPI
from wechat_sdk_python.store.api.shop.channels_shop_product.shop import ShopAPI
from wechat_sdk_python.store.api.shop.channels_shop_product.stock import StockAPI
from wechat_sdk_python.store.api.shop.coupon import CouponAPI
from wechat_sdk_python.store.api.shop.mini_and_store.basic import BasicAPI
from wechat_sdk_python.store.api.shop.supplier.order import OrderAPI as SupplierOrderAPI
from wechat_sdk_python.store.api.supplier.delivery.shipping import ShippingAPI
from wechat_sdk_python.store.api.supplier.dropship.dropship_order import (
    DropshipOrderAPI,
)
from wechat_sdk_python.store.api.talent.basics import BasicsAPI
from wechat_sdk_python.store.api.talent.order import OrderAPI
from wechat_sdk_python.store.api.talent.window import WindowAPI
from wechat_sdk_python.store.exceptions import StoreAPIError, StoreSystemError

TESTS = Path(__file__).parent
ROUTES = [
    json.loads(line)
    for line in (TESTS / "fixtures/store_routes.jsonl").read_text().splitlines()
]
ROLE_COUNTS = {"shop": 291, "talent": 12, "league_head_supplier": 86, "supplier": 70}


@pytest.mark.parametrize("partnum", [0, 10001])
def test_video_upload_validates_query_before_sending_file(partnum):
    with mock_account(
        StoreClient, lambda _: pytest.fail("unexpected HTTP request")
    ) as client:
        with pytest.raises(ValidationError, match="partnum"):
            ResourceAPI(client).video_upload_part(
                video_upload_key="key", partnum=partnum, media=b"video"
            )


def test_inventory_matches_public_methods_and_contracts():
    inventory = {}
    document = (TESTS.parent / "docs/store-api-inventory.md").read_text()
    for line in document.splitlines():
        if line.startswith("### `"):
            _, module, _, filename, _ = line.split("`")
            assert filename == module.replace(".", "/") + ".py"
        elif match := re.fullmatch(
            r"\| `([^`]+)` \| `([^`]+)` \| \[.*?\]\((.*?)\) \|", line
        ):
            name, path, url = match.groups()
            inventory[f"{module}.{name}"] = (path, url)

    methods = {}
    with StoreClient() as client:
        for info in walk_packages(api.__path__, api.__name__ + "."):
            group = info.name.removeprefix(api.__name__ + ".")
            if group.split(".")[0] not in ROLE_COUNTS or info.ispkg:
                continue
            resource = bind_resource(client, group)
            for name, method in inspect.getmembers(resource, inspect.ismethod):
                if not name.startswith("_") and name == method.__name__:
                    methods[f"{group}.{name}"] = inspect.getdoc(method)
    assert Counter(name.split(".")[0] for name in methods) == ROLE_COUNTS
    assert len({name.rsplit(".", 1)[0] for name in methods}) == 76
    assert len(ROUTES) == len(inventory) == 459
    assert {r["method"] for r in ROUTES} == methods.keys() == inventory.keys()
    for route in ROUTES:
        name = route["method"]
        path, url = inventory[name]
        assert route["path"] == path
        assert url in methods[name]
        assert methods[name].startswith(
            f"接口英文名：{route['official']}.\n\n该接口用于"
        )


@pytest.mark.parametrize("route", ROUTES, ids=[r["method"] for r in ROUTES])
def test_store_request(route):
    query = route.get("query", {})
    body = route.get("body")
    form = route.get("form", {})
    response = route.get("response", {"errcode": 0})
    if response == "@binary":
        response = PNG
    requests = []

    def handler(request):
        requests.append(request)
        assert request.method == route["verb"]
        assert request.url.scheme == "https"
        assert request.url.host == "api.weixin.qq.com"
        assert request.url.path == route["path"]
        assert request.url.params == httpx.QueryParams(query)
        if form:
            sent = parts(request)
            assert sent.keys() == form.keys()
            for name, value in form.items():
                assert sent[name].get_payload(decode=True) == (
                    PNG if value == "@file" else value.encode()
                )
        elif body is None:
            assert request.content == b""
        else:
            assert request.headers["content-type"] == "application/json"
            assert json.loads(request.content) == body
        if isinstance(response, bytes):
            return httpx.Response(200, content=response)
        return httpx.Response(200, json=response)

    args = {**query, **(body or {}), **form}
    for key in ("access_token", "grant_type", "secret", "appsecret", "rule_id"):
        args.pop(key, None)
    if route["path"].startswith("/cgi-bin/") or route["official"] == "getwindowdetail":
        args.pop("appid", None)
    args = {k: BytesIO(PNG) if v == "@file" else v for k, v in args.items()}
    with mock_account(StoreClient, handler) as client:
        assert response_data(bind_route(client, route["method"])(**args)) == response
    assert len(requests) == 1


def test_talent_commission_and_window():
    requests = []
    responses = iter(
        [
            {
                "order_list": [{"order_id": "O1", "sku_id": "S1", "special_id": "01"}],
                "has_more": True,
                "next_key": "p2",
            },
            {"order_list": [], "has_more": False},
            {"commission_info": {"actual_settlement": "1.20"}},
            {"commission_info": {"actual_settlement": "1.21"}},
            {"errcode": 10001, "errmsg": "invalid order"},
            {"products": [{"product_id": 1001}]},
            {"product": {"product_id": "1001"}},
        ]
    )

    def handler(request):
        assert dict(request.url.params) == {"access_token": "stored"}
        requests.append((request.url.path, json.loads(request.content)))
        return httpx.Response(200, json=next(responses))

    with mock_account(StoreClient, handler) as client:
        orders = OrderAPI(client)
        page = orders.get_order_list(page_size=1, create_time_gt=1, create_time_lt=100)
        orders.get_order_list(page_size=1, next_key=page.next_key)
        order = page.order_list[0]
        assert (
            orders.get_order_detail(
                order_id=order.order_id, sku_id=order.sku_id
            ).commission_info.actual_settlement
            == "1.20"
        )
        assert (
            orders.get_order_detail(
                **order.model_dump(exclude_unset=True)
            ).commission_info.actual_settlement
            == "1.21"
        )
        with pytest.raises(WeChatAPIError) as exc:
            orders.get_order_detail(**order.model_dump(exclude_unset=True))
        assert exc.value.code == 10001
        window = WindowAPI(client)
        product_id = window.get_product_list(page_size=1).products[0].product_id
        assert (
            window.get_product_detail(product_id=str(product_id)).product.product_id
            == "1001"
        )
    assert requests[1][1] == {"page_size": 1, "next_key": "p2"}
    assert requests[2:4] == [
        ("/channels/ec/talent/get_order_detail", {"order_id": "O1", "sku_id": "S1"}),
        (
            "/channels/ec/talent/get_order_detail",
            {"order_id": "O1", "sku_id": "S1", "special_id": "01"},
        ),
    ]


@pytest.mark.parametrize(
    "method,query,body",
    [
        (
            "shop.api_mgnt.resource.img_upload",
            {"upload_type": 1, "resp_type": 0},
            {"img_url": "https://example.org/image"},
        ),
        (
            "shop.api_mgnt.resource.img_upload_v2",
            {"upload_type": 1, "scene_type": 0},
            {"img_url": "https://example.org/image"},
        ),
        (
            "shop.mini_and_store.basic.upload_ec",
            {"upload_type": 1},
            {"file_url": "https://example.org/file", "openid": "buyer"},
        ),
    ],
)
def test_url_uploads(method, query, body):
    def handler(request):
        assert request.url.params == httpx.QueryParams(
            {**query, "access_token": "stored"}
        )
        assert json.loads(request.content) == body
        return httpx.Response(200, json={"media_id": "media"})

    with mock_account(StoreClient, handler) as client:
        assert bind_route(client, method)(**query, **body).media_id == "media"


def test_media_download_and_error():
    replies = iter(
        [PNG, b'{"errcode":40007,"errmsg":"invalid media_id"}', b'{"errcode":0}']
    )

    def handler(request):
        return httpx.Response(
            200,
            content=next(replies),
            headers={"Content-Type": "application/octet-stream"},
        )

    with mock_account(StoreClient, handler) as client:
        get = ResourceAPI(client).get_data_by_media_id
        assert get(media_id="media") == PNG
        with pytest.raises(StoreAPIError) as exc:
            get(media_id="bad")
        assert (exc.value.errcode, exc.value.errmsg) == (40007, "invalid media_id")
        with pytest.raises(StoreSystemError, match="file download"):
            get(media_id="missing-file")


@pytest.mark.parametrize(
    "url",
    [
        "http://cos.tencent.com/file",
        "https://cos.tencent.com.example.org/file",
        "https://user@cos.tencent.com/file",
        "https://cos.tencent.com:8000/file",
        "//evil.example/file",
        None,
    ],
)
def test_download_url_is_checked_before_returning(url):
    def handler(request):
        assert request.url.path == "/channels/ec/open/get_download_url"
        return httpx.Response(200, json={"url": url})

    with mock_account(StoreClient, handler) as client:
        with pytest.raises(WeChatTransportError, match="download URL"):
            BasicAPI(client).get_download_url(openid="buyer", order_id="O1")


@pytest.mark.parametrize(
    "method,kwargs",
    [
        (
            "shop.channels_shop_delivery.delivery.send_delivery",
            {"order_id": 42, "delivery_list": []},
        ),
        ("shop.api_mgnt.common.get_access_token", {}),
        ("supplier.basics.clear_quota_by_app_secret", {}),
    ],
)
def test_write_and_token_issuance_are_sent_once(method, kwargs):
    calls = []

    def fail(request):
        calls.append(request)
        raise httpx.ReadTimeout("connection lost", request=request)

    with mock_account(StoreClient, fail, max_retries=3) as client:
        with pytest.raises(WeChatTransportError):
            bind_route(client, method)(**kwargs)
    assert len(calls) == 1


def test_merchant_assigns_order_and_supplier_fulfils_with_own_token():
    events = []

    def handler(request):
        path = request.url.path
        events.append((path, dict(request.url.params), json.loads(request.content)))
        if path == "/channels/ec/order/dropship/supplier/list":
            return httpx.Response(200, json={"ds_order_id_list": ["D1"]})
        return httpx.Response(200, json={"errcode": 0})

    with httpx.Client(transport=httpx.MockTransport(handler)) as http:
        merchant = StoreClient(app_id="shop-id", http_client=http)
        supplier = StoreClient(app_id="supplier-id", http_client=http)
        merchant.token_store.set("access_token", "shop-token")
        supplier.token_store.set("access_token", "supplier-token")
        items = [{"spu_id": "P1", "sku_id": "S1", "product_cnt": 1}]
        SupplierOrderAPI(merchant).dropship_assign(
            order_id="O1", supplier_appid="supplier-id", dropship_product_list=items
        )
        orders = DropshipOrderAPI(supplier)
        order_id = orders.dropship_list(
            shop_appid="shop-id", status=0
        ).ds_order_id_list[0]
        orders.dropship_get(ds_order_id=order_id)
        shipping = ShippingAPI(supplier)
        package = {
            "delivery_id": "YD",
            "waybill_id": "W1",
            "product_infos": [{"product_id": "P1", "sku_id": "S1", "product_cnt": 1}],
        }
        shipping.delivery_send(ds_order_id=order_id, delivery_list=[package])
        changes = [{"old": package, "new": {**package, "waybill_id": "W2"}}]
        shipping.delivery_update(ds_order_id=order_id, change_infos=changes)
        shipping.delivery_send(supply_order_id="SUP1", delivery_list=[package])
    prefix = "/channels/ec/order/dropship/"
    assert events[0] == (
        prefix + "assign",
        {"access_token": "shop-token"},
        {
            "order_id": "O1",
            "supplier_appid": "supplier-id",
            "dropship_product_list": items,
        },
    )
    assert all(
        query == {"access_token": "supplier-token"} for _, query, _ in events[1:]
    )
    assert [(path, body) for path, _, body in events[1:]] == [
        (prefix + "supplier/list", {"shop_appid": "shop-id", "status": 0}),
        (prefix + "supplier/get", {"ds_order_id": "D1"}),
        (
            prefix + "supplier/delivery/send",
            {"ds_order_id": "D1", "delivery_list": [package]},
        ),
        (
            prefix + "supplier/delivery/update",
            {"ds_order_id": "D1", "change_infos": changes},
        ),
        (
            prefix + "supplier/delivery/send",
            {"supply_order_id": "SUP1", "delivery_list": [package]},
        ),
    ]


def test_product_upload_category_and_stock(tmp_path):
    image_url = "https://mmecimage.cn/p/shop/image"
    uploaded_urls = []
    path = tmp_path / "head.png"
    path.write_bytes(PNG)
    image = BytesIO(PNG)
    sku = {
        "sale_price": 1200,
        "stock_num": 3,
        "sku_attrs": [{"attr_key": "颜色", "attr_value": "蓝"}],
    }

    def handler(request):
        route = request.url.path
        if route == "/shop/ec/basics/img/uploadv2":
            assert parts(request)["media"].get_payload(decode=True) == PNG
            return httpx.Response(
                200,
                json={"img_info": {"img_url": f"{image_url}/{len(uploaded_urls) + 1}"}},
            )
        if route == "/shop/ec/category/all":
            return httpx.Response(
                200, json={"cats_v2": [{"cat_and_qua": [{"cat": {"cat_id": "6000"}}]}]}
            )
        body = json.loads(request.content)
        if route == "/channels/ec/product/add":
            assert body == {
                "title": "蓝色商品",
                "head_imgs": [f"{image_url}/{i}" for i in (1, 2, 3)],
                "deliver_method": 0,
                "cats_v2": [{"cat_id": "6000"}],
                "skus": [sku],
                "listing": 0,
            }
            return httpx.Response(200, json={"data": {"product_id": "P1"}})
        assert route == "/channels/ec/product/stock/get"
        assert body == {"product_id": "P1", "sku_id": "S1"}
        return httpx.Response(200, json={"data": {"normal_stock_num": 3}})

    with mock_account(StoreClient, handler) as client:
        for source in (path, image, PNG):
            uploaded = ResourceAPI(client).img_upload_v2(
                upload_type=0, scene_type=0, media=source
            )
            uploaded_urls.append(uploaded.img_info.img_url)
        assert not image.closed
        categories = ChannelsShopCategoryAPI(client).get_all_category().cats_v2
        product = ShopAPI(client).add_product(
            title="蓝色商品",
            head_imgs=uploaded_urls,
            cats_v2=[categories[0].cat_and_qua[0].cat.model_dump(exclude_unset=True)],
            skus=[sku],
            listing=0,
        )
        result = StockAPI(client).get_stock(
            product_id=product.data.product_id, sku_id="S1"
        )
        assert result.data.normal_stock_num == 3


def test_shop_coupon_creation_and_lookup():
    def handler(request):
        body = json.loads(request.content)
        if request.url.path == "/channels/ec/coupon/create":
            assert body["receive_info"]["limit_num_one_person"] == 1
            assert body["discount_info"]["discount_fee"] == 50
            assert "ext_info" not in body
            return httpx.Response(200, json={"data": {"coupon_id": "C1"}})
        assert request.url.path == "/channels/ec/coupon/get"
        assert body == {"coupon_id": "C1"}
        return httpx.Response(200, json={"coupon": {"coupon_id": "C1", "status": 2}})

    with mock_account(StoreClient, handler) as client:
        coupon = CouponAPI(client)
        result = coupon.create_coupon(
            type=2,
            name="店铺券",
            discount_info={"discount_fee": 50},
            promote_info={"promote_type": 1},
            receive_info={"limit_num_one_person": 1, "total_num": 100},
            valid_info={"valid_type": 2, "valid_day_num": 7},
        )
        assert coupon.get_coupon(coupon_id=result.data.coupon_id).coupon.status == 2


def test_agency_promotes_cooperative_product_for_a_talent():
    events = []

    def handler(request):
        assert dict(request.url.params) == {"access_token": "stored"}
        body = json.loads(request.content)
        events.append(body)
        if request.url.path.endswith("/cooperativeitem/list/get"):
            return httpx.Response(
                200,
                json={
                    "list": [
                        {"product_id": 17, "head_supplier_item_link": "weixinstore/17"}
                    ]
                },
            )
        if "get_product_promotion_link" in request.url.path:
            return httpx.Response(200, json={"short_link": "weixinstore/short"})
        return httpx.Response(200, json={"errcode": 0})

    with mock_account(StoreClient, handler, app_id="agency") as client:
        item = (
            GetShopAPI(client)
            .get_cooperative_item_list(commission_type=1, page_size=1)
            .list[0]
        )
        OpenTalentWindowAPI(client).add_window(
            product_id=item.product_id,
            opentalentid="talent",
            product_link=item.head_supplier_item_link,
            is_hide_for_window=False,
        )
        result = SharerGetShopAPI(client).get_product_promotion_link_info(
            product_id=item.product_id, shop_appid="shop", sharer_appid="sharer"
        )
        assert result.short_link == "weixinstore/short"
        LeagueHeadSupplierOrderAPI(client).get_order_list(
            appid="shop", page_size=1, sharer_appid="sharer"
        )
    assert events[1] == {
        "product_id": 17,
        "opentalentid": "talent",
        "product_link": "weixinstore/17",
        "is_hide_for_window": False,
    }
    assert events[2] == {
        "product_id": 17,
        "shop_appid": "shop",
        "sharer_appid": "sharer",
    }
    assert events[3] == {"appid": "shop", "page_size": 1, "sharer_appid": "sharer"}


@pytest.mark.parametrize(
    "group",
    [
        "shop.api_mgnt.common",
        "talent.basics",
        "league_head_supplier.basic",
        "supplier.basics",
    ],
)
def test_role_uses_its_accounts_credentials_for_quota(group):
    role = group.split(".")[0]

    def handler(request):
        if request.url.path == "/cgi-bin/token":
            assert dict(request.url.params) == {
                "grant_type": "client_credential",
                "appid": role,
                "secret": f"{role}-secret",
            }
            return httpx.Response(
                200, json={"access_token": f"{role}-token", "expires_in": 7200}
            )
        assert dict(request.url.params) == {"access_token": f"{role}-token"}
        if request.url.path == "/cgi-bin/openapi/quota/get":
            assert json.loads(request.content) == {"cgi_path": "/cgi-bin/token"}
            return httpx.Response(200, json={"quota": {"daily_limit": 2000}})
        assert request.url.path == "/cgi-bin/clear_quota"
        assert json.loads(request.content) == {"appid": role}
        return httpx.Response(200, json={"errcode": 0})

    with mock_account(
        StoreClient, handler, app_id=role, secret_id=f"{role}-secret"
    ) as client:
        api = bind_resource(client, group)
        client.token_store.set("access_token", api.get_access_token().access_token)
        assert api.get_api_quota(cgi_path="/cgi-bin/token").quota.daily_limit == 2000
        api.clear_quota()


def test_store_quota_encryption_and_unsigned_response():
    from cryptography.hazmat.primitives.asymmetric import rsa

    from wechat_sdk_python.store import APIEncryption

    app_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    platform_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    config = APIEncryption(
        "app", "serial", b"x" * 32, app_key, {"platform": platform_key.public_key()}
    )
    platform_config = APIEncryption(
        "app", "serial", b"x" * 32, platform_key, {"app-key": app_key.public_key()}
    )

    def handler(request):
        assert dict(request.url.params) == {"access_token": "stored"}
        assert request.headers["Wechatmp-AppId"] == "app"
        signed = httpx.Response(
            200,
            headers={**request.headers, "Wechatmp-Serial": "app-key"},
            content=request.content,
            request=request,
        )
        assert platform.decrypt_response(signed) == {"cgi_path": "/cgi-bin/token"}
        if request.url.path == "/cgi-bin/openapi/quota/get":
            content, headers = platform.encrypt_request(
                request.url, {"quota": {"daily_limit": 123}}
            )
            return httpx.Response(
                200, content=content, headers={**headers, "Wechatmp-Serial": "platform"}
            )
        raise AssertionError(request.url.path)

    with (
        StoreClient(encryption=platform_config) as platform,
        mock_account(StoreClient, handler, encryption=config) as client,
    ):
        assert CommonAPI(client).get_api_quota(cgi_path="/cgi-bin/token").model_dump(
            exclude_unset=True
        ) == {"quota": {"daily_limit": 123}}
    with mock_account(
        StoreClient,
        lambda _: httpx.Response(200, json={"errcode": 0}),
        encryption=config,
    ) as client:
        with pytest.raises(WeChatTransportError):
            BasicsAPI(client).clear_quota()


@pytest.mark.parametrize(
    "method,args,response",
    [
        (
            "shop.kf.cos_upload",
            {"msg_type": "file", "open_id": "buyer", "file": b"content"},
            {"cos_url": "https://example.org/file"},
        ),
        (
            "shop.api_mgnt.resource.video_get_play_info",
            {"video_upload_key": "key"},
            {"data": {"url": "https://notwxapp.tc.qq.com/video"}},
        ),
    ],
)
def test_media_links_are_bound_to_their_resource(method, args, response):
    with mock_account(
        StoreClient, lambda _: httpx.Response(200, json=response)
    ) as client:
        with pytest.raises(WeChatTransportError, match="download URL"):
            bind_route(client, method)(**args)


def test_custom_file_upload_preserves_filename_and_mime_type():
    def handler(request):
        file = parts(request)["file"]
        assert file.get_filename() == "drawing.dwg"
        assert file.get_content_type() == "application/acad"
        assert file.get_payload(decode=True) == b"CAD data"
        assert dict(request.url.params) == {
            "upload_type": "0",
            "openid": "buyer",
            "access_token": "stored",
        }
        return httpx.Response(200, json={"media_id": "media"})

    with mock_account(StoreClient, handler) as client:
        with BytesIO(b"CAD data") as stream:
            result = BasicAPI(client).upload_ec(
                upload_type=0,
                openid="buyer",
                file=("drawing.dwg", stream, "application/acad"),
            )
            assert result.media_id == "media"
            assert not stream.closed


def test_talent_product_pagination_and_list_to_detail():
    bodies = []

    def handler(request):
        bodies.append(json.loads(request.content))
        if request.url.path.endswith("list/get"):
            return httpx.Response(200, json={"products": [{"product_id": "12345"}]})
        return httpx.Response(200, json={"errcode": 0})

    with mock_account(StoreClient, handler) as client:
        window = WindowAPI(client)
        for kwargs in (
            {"page_size": 1, "page_index": 1, "last_buffer": "cursor"},
            {"page_size": 500, "page_index": 21},
        ):
            with pytest.raises(ValidationError):
                window.get_product_list(**kwargs)
        result = window.get_product_list(page_size=500, page_index=20)
        window.get_product_detail(product_id=result.products[0].product_id)
        window.get_product_detail(product_id="0001")
        window.get_product_list(page_size=10, last_buffer="cursor")
    assert bodies == [
        {"page_size": 500, "page_index": 20},
        {"product_id": "12345"},
        {"product_id": "0001"},
        {"page_size": 10, "last_buffer": "cursor"},
    ]


def test_blindbox_multiple_items_on_wire():
    items = [{"item_unique_id": "a"}, {"item_unique_id": "b"}]

    def handler(request):
        assert json.loads(request.content) == {"order_id": "order", "item_list": items}
        return httpx.Response(200, json={"errcode": 0})

    with mock_account(StoreClient, handler) as client:
        ChannelsShopOrderAPI(client).set_blind_box_item(
            order_id="order", item_list=items
        )


def test_order_list_ids_can_be_used_in_all_three_numeric_update_requests():
    order_id = "3704612354559743232"
    sent = []

    def respond(request):
        sent.append(json.loads(request.content))
        return httpx.Response(
            200,
            json={"order_id_list": [order_id]}
            if request.url.path.endswith("/list/get")
            else {"errcode": 0},
        )

    with mock_account(StoreClient, respond) as client:
        api = ChannelsShopOrderAPI(client)
        page = api.get_order_list(
            update_time_range={"start_time": 0, "end_time": 604800}
        )
        value = page.order_id_list[0]
        api.change_order_price(
            order_id=value, change_order_infos=[], change_express=False
        )
        api.change_order_address(order_id=value, user_address={})
        api.change_delivery_info(order_id=value, delivery_list=[])
        for invalid in ("not-a-number", False, 3.5):
            with pytest.raises(ValidationError):
                api.change_order_address(order_id=invalid, user_address={})
    assert [request["order_id"] for request in sent[1:]] == [int(order_id)] * 3


@pytest.mark.parametrize(
    "ranges",
    [
        {},
        {"create_time_range": {}},
        {"update_time_range": {"start_time": 2, "end_time": 1}},
        {"create_time_range": {"start_time": 0, "end_time": 604801}},
        {"update_time_range": {"start_time": False, "end_time": 10}},
    ],
)
def test_shop_order_list_validates_time_ranges(ranges):
    with mock_account(
        StoreClient, lambda _: pytest.fail("unexpected request")
    ) as client:
        with pytest.raises(ValidationError):
            ChannelsShopOrderAPI(client).get_order_list(**ranges)


def test_shop_and_supplier_share_category_models_and_keep_original_imports():
    from wechat_sdk_python.store.models import category
    from wechat_sdk_python.store.models.shop import channels_shop_category as shop
    from wechat_sdk_python.store.models.supplier.supply import (
        supply_category as supplier,
    )

    for role in (shop, supplier):
        assert role.GetAllCategoryResponse is category.GetAllCategoryResponse
        assert (
            role.GetAllCategoryCatsCatAndQuaQuaCertGroupListLicenseListLicenseFieldList
            is category.LicenseField
        )
        data = {"cats_v2": [{"cat_and_qua": [{"cat": {"cat_id": "42", "leaf": True}}]}]}
        result = role.GetAllCategoryResponse.model_validate(data)
        assert isinstance(result.cats_v2[0].cat_and_qua[0].cat, category.CategoryV2)
        assert result.model_dump(exclude_unset=True) == data
