import json
from concurrent.futures import ThreadPoolExecutor
from operator import attrgetter
from threading import Barrier

import httpx
import pytest
from pydantic import ValidationError

from wechat_sdk.channels import ChannelsClient
from wechat_sdk.core import MemoryTokenStore, WeChatTransportError
from wechat_sdk.miniapp import MiniAppClient
from wechat_sdk.official_account import OfficialAccountClient
from wechat_sdk.store import StoreClient


@pytest.mark.parametrize(
    ("client_type", "method"),
    [
        (OfficialAccountClient, "base.getcallbackip"),
        (MiniAppClient, "open_api_mgnt.getcallbackip"),
        (ChannelsClient, "basic.getcallbackip"),
        (StoreClient, "talent.basics.getcallbackip"),
    ],
)
def test_business_requests_fetch_reuse_and_renew(client_type, method, monkeypatch):
    now = 1000
    issued = []
    seen = []
    monkeypatch.setattr("wechat_sdk.core.session.time", lambda: now)

    def handler(request):
        if request.url.path == "/cgi-bin/stable_token":
            assert request.method == "POST"
            assert not request.url.params
            assert json.loads(request.content) == {
                "appid": "app",
                "secret": "secret",
                "grant_type": "client_credential",
                "force_refresh": False,
            }
            issued.append(f"token-{len(issued)}")
            return httpx.Response(
                200, json={"access_token": issued[-1], "expires_in": 7200}
            )
        assert request.url.path == "/cgi-bin/getcallbackip"
        seen.append(request.url.params["access_token"])
        return httpx.Response(200, json={"ip_list": []})

    with httpx.Client(transport=httpx.MockTransport(handler)) as http:
        client = client_type(app_id="app", secret_id="secret", http_client=http)
        call = attrgetter(method)(client)
        assert not issued
        call()
        now += 7139
        call()
        assert client.get_access_token() == "token-0"
        now += 1
        call()
        assert seen == ["token-0", "token-0", "token-1"]
        assert issued == ["token-0", "token-1"]


def test_business_methods_use_client_token_and_oauth_skips_it():
    seen = []

    def handler(request):
        assert request.url.path != "/cgi-bin/stable_token"
        seen.append(request.url.params.get("access_token"))
        if request.url.path == "/sns/oauth2/access_token":
            return httpx.Response(
                200,
                json={
                    "openid": "user",
                    "access_token": "oauth",
                    "refresh_token": "refresh",
                    "expires_in": 7200,
                },
            )
        return httpx.Response(200, json={"ip_list": []})

    with httpx.Client(transport=httpx.MockTransport(handler)) as http:
        client = OfficialAccountClient(app_id="a", secret_id="s", http_client=http)
        client.webdev.access.snsaccesstoken("code")
        client.token_store.set("access_token", "external")
        client.base.getcallbackip()
        with pytest.raises(ValidationError):
            client.base.getcallbackip(access_token="explicit")
        assert client.get_access_token() == "external"
    assert seen == [None, "external"]


def test_concurrent_token_requests_and_shared_account_cache():
    issued = []
    store = MemoryTokenStore()
    start = Barrier(4)

    def handler(request):
        appid = json.loads(request.content)["appid"]
        issued.append(appid)
        return httpx.Response(
            200, json={"access_token": appid + "-token", "expires_in": 7200}
        )

    with httpx.Client(transport=httpx.MockTransport(handler)) as http:

        def client(appid):
            return OfficialAccountClient(
                app_id=appid, secret_id="s", token_store=store, http_client=http
            )

        first = client("a")

        def read(_):
            start.wait(timeout=5)
            return first.get_access_token()

        with ThreadPoolExecutor(max_workers=4) as pool:
            assert list(pool.map(read, range(4))) == ["a-token"] * 4
        assert client("a").get_access_token() == "a-token"
        assert client("b").get_access_token() == "b-token"
    assert issued == ["a", "b"]


@pytest.mark.parametrize(
    "bad",
    [
        {"errcode": 0, "errmsg": "ok"},
        {"expires_in": 5},
        {"access_token": "bad", "expires_in": 0},
    ],
)
def test_failed_fetch_does_not_send_business_request_or_poison_cache(bad):
    responses = iter([bad, {"access_token": "ok", "expires_in": 7200}])

    def handler(request):
        assert request.url.path == "/cgi-bin/stable_token"
        return httpx.Response(200, json=next(responses))

    with httpx.Client(transport=httpx.MockTransport(handler)) as http:
        client = OfficialAccountClient(app_id="a", secret_id="s", http_client=http)
        with pytest.raises(WeChatTransportError):
            client.base.getcallbackip()
        assert client.get_access_token() == "ok"
