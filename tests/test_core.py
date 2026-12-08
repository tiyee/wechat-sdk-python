from inspect import signature

import httpx
import pytest

from wechat_sdk_python.core import (
    BaseWeChatAPI,
    BaseWeChatClient,
    MemoryTokenStore,
)
from wechat_sdk_python.work.client import WorkClient


def test_memory_token_store_expiry_preserves_renewals_and_permanent_values(monkeypatch):
    now = 100
    monkeypatch.setattr("wechat_sdk_python.core.session.time", lambda: now)
    store = MemoryTokenStore()
    store.set_with_expiry("expired", "old", 101)
    store.set_with_expiry("renewed", "old", 101)
    store.set_with_expiry("renewed", "new", 110)
    store.set_with_expiry("permanent", "old", 101)
    store.set("permanent", "new")
    with pytest.raises(ValueError, match="finite"):
        store.set_with_expiry("permanent", "invalid", float("nan"))
    now = 101
    assert store.get("renewed") == "new"
    assert "expired" not in store._values
    assert store.get("permanent") == "new"
    now = 110
    assert store.get("renewed") is None


def test_work_client_api_domain():
    with WorkClient() as client:
        assert str(client.api_class._url("/")) == "https://qyapi.weixin.qq.com/"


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
        response = BaseWeChatAPI(client)._request("GET", "/example")
        assert response.request.method == "GET"
        assert str(response.url) == "https://api.weixin.qq.com/example"
