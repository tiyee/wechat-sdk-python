"""Conditional identifiers in Mini Program waybills and shop promotion plans."""

import asyncio
import json

import httpx
import pytest
from account_contracts import mock_account
from pydantic import ValidationError

from wechat_sdk_python.miniapp import MiniAppClient
from wechat_sdk_python.miniapp.aio_api.express.express_by_business import (
    ExpressByBusinessAPI as AsyncExpressAPI,
)
from wechat_sdk_python.miniapp.api.express.express_by_business import (
    ExpressByBusinessAPI,
)
from wechat_sdk_python.store import StoreClient
from wechat_sdk_python.store.aio_api.league_head_supplier.open_talent.get_shop import (
    GetShopAPI as AsyncShopAPI,
)
from wechat_sdk_python.store.api.league_head_supplier.open_talent.get_shop import (
    GetShopAPI,
)


@pytest.fixture(params=[False, True], ids=["sync", "async"])
def endpoint(request):
    asynchronous = request.param
    sent = []

    def respond(req):
        sent.append(json.loads(req.content))
        return httpx.Response(200, json={"errcode": 0})

    def invoke(client_type, sync_api, async_api, method, *args, **kwargs):
        if not asynchronous:
            with mock_account(client_type, respond) as client:
                return getattr(sync_api(client), method)(*args, **kwargs)

        async def send():
            async with httpx.AsyncClient(
                transport=httpx.MockTransport(respond)
            ) as http:
                with mock_account(
                    client_type, respond, async_http_client=http
                ) as client:
                    return await getattr(async_api(client), method)(*args, **kwargs)

        return asyncio.run(send())

    return invoke, sent


def test_waybill_open_id_and_legacy_arguments(endpoint):
    invoke, sent = endpoint
    api = (MiniAppClient, ExpressByBusinessAPI, AsyncExpressAPI, "add_order")
    details = dict(
        sender={"name": "sender"},
        receiver={"name": "receiver"},
        cargo={"count": 2},
        shop={"wxa_path": "pages/order"},
        insured={"use_insured": 0},
        service={"service_type": 1},
    )
    base = dict(order_id="order", delivery_id="carrier", biz_id="account", **details)

    for optional in ({}, {"open_id": None}):
        invoke(*api, **base, add_source=2, wx_app_id="app", **optional)
        assert sent[-1] == {**base, "add_source": 2, "wx_appid": "app", "take_mode": 0}
        with pytest.raises(ValidationError, match="open_id"):
            invoke(*api, **base, add_source=0, **optional)

    invoke(*api, **base, add_source=0, openid="recipient")
    invoke(
        *api,
        "order",
        "recipient",
        "carrier",
        "account",
        0,
        details["sender"],
        details["receiver"],
        details["cargo"],
        details["shop"],
        details["insured"],
        details["service"],
    )
    assert len(sent) == 4
    assert (
        sent[-1]
        == sent[-2]
        == {**base, "add_source": 0, "openid": "recipient", "take_mode": 0}
    )


@pytest.mark.parametrize(
    "method,options",
    [
        ("add_second_head_supplier_item", {"plan_type": 2, "service_ratio": 1000}),
        ("update_second_head_supplier_item", {"plan_type": 2, "update_type": 2}),
    ],
)
def test_supplier_item_requires_at_least_one_identifier(endpoint, method, options):
    invoke, sent = endpoint
    api = (StoreClient, GetShopAPI, AsyncShopAPI, method)
    link = "https://example.com/item"
    for identifiers in (
        {"cooperative_item_id": 42},
        {"head_supplier_item_link": link},
        {"cooperative_item_id": 42, "head_supplier_item_link": link},
    ):
        invoke(*api, **options, **identifiers)
        assert sent[-1] == {**options, **identifiers}

    for missing in ({}, {"cooperative_item_id": None, "head_supplier_item_link": None}):
        with pytest.raises(ValidationError, match="cooperative_item_id"):
            invoke(*api, **options, **missing)
    assert len(sent) == 3
