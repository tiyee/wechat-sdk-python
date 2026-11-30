import json
from inspect import signature
from typing import Optional
from urllib.parse import parse_qsl

import httpx
import pytest
from pydantic import Field, ValidationError

from wechat_sdk.core import (
    BaseWeChatClient,
    MemoryTokenStore,
    WeChatTransportError,
    request_parser,
)
from wechat_sdk.core.models import BaseRequest
from wechat_sdk.open_platform import OpenPlatformClient
from wechat_sdk.open_platform.api.user import UserAPI
from wechat_sdk.work.client import WorkClient


def test_token_injection_and_explicit_override():
    store = MemoryTokenStore()
    store.set("access_token", "stored")
    store.set("ticket", "ticket-value")
    seen = []

    def handler(request):
        seen.append(request.url.params["access_token"])
        return httpx.Response(200, json={})

    with httpx.Client(
        base_url="https://example.test", transport=httpx.MockTransport(handler)
    ) as http:
        client = OpenPlatformClient(http_client=http, token_store=store)
        client.request("GET", "/")
        client.request("GET", "/", params={"access_token": "explicit"})
    assert seen == ["stored", "explicit"]
    assert store.get("ticket") == "ticket-value"
    assert store.get("missing") is None


@pytest.mark.parametrize("body_option", ["json", "data"])
def test_request_parser_validates_body_independently_of_query(body_option):
    class Body(BaseRequest):
        item_id: str = Field(serialization_alias="itemId")
        offset: int = 0
        enabled: bool = False
        cursor: Optional[str] = None

    sent = []

    def handle(request):
        sent.append(request)
        return httpx.Response(200, json={})

    with httpx.Client(transport=httpx.MockTransport(handle)) as http:
        client = OpenPlatformClient(http_client=http, token_store=MemoryTokenStore())
        client.token_store.set("access_token", "stored")
        api = UserAPI(client)
        options = {
            "params": {"item_id": "query-only"},
            "request_parser": request_parser(Body),
        }
        api._request("POST", "/example", **{body_option: {"item_id": "123"}}, **options)
        for invalid, error in [
            ({}, "item_id"),
            ({"item_id": "123", "extra": 1}, "extra"),
        ]:
            with pytest.raises(ValidationError, match=error):
                api._request("POST", "/example", **{body_option: invalid}, **options)

    (request,) = sent
    assert dict(request.url.params) == {
        "access_token": "stored",
        "item_id": "query-only",
    }
    if body_option == "json":
        assert json.loads(request.content) == {
            "itemId": "123",
            "offset": 0,
            "enabled": False,
        }
    else:
        assert dict(parse_qsl(request.content.decode())) == {
            "itemId": "123",
            "offset": "0",
            "enabled": "false",
        }


def test_retry_is_limited_to_safe_methods():
    calls = []

    def handler(request):
        calls.append(request.method)
        return httpx.Response(503 if len(calls) == 1 else 200, json={})

    with httpx.Client(
        base_url="https://example.test", transport=httpx.MockTransport(handler)
    ) as http:
        client = OpenPlatformClient(http_client=http, max_retries=1)
        assert client.request("GET", "/") == {}
        assert calls == ["GET", "GET"]
        calls.clear()
        with pytest.raises(WeChatTransportError):
            client.request("POST", "/")
        assert calls == ["POST"]


def test_platform_clients_and_api_group():
    with OpenPlatformClient() as client:
        assert UserAPI(client).client is client
    with WorkClient() as client:
        assert str(client.api_class._url("/")) == "https://qyapi.weixin.qq.com/"


def test_invalid_retry_count():
    with pytest.raises(ValueError):
        OpenPlatformClient(max_retries=-1)


def test_base_client_only_requires_module_request_implementation():
    assert list(signature(BaseWeChatClient).parameters) == [
        "timeout",
        "http_client",
        "token_store",
        "max_retries",
    ]
    with pytest.raises(TypeError, match="abstract"):
        BaseWeChatClient()

    class CustomClient(BaseWeChatClient):
        def request(self, method, path, *, api=None, **options):
            return self.http_client.request(method, api._url(path), **options)

    with httpx.Client(
        transport=httpx.MockTransport(lambda _: httpx.Response(200))
    ) as http:
        client = CustomClient(http_client=http)
        response = UserAPI(client)._request("GET", "/example")
        assert response.request.method == "GET"
        assert str(response.url) == "https://api.weixin.qq.com/example"
