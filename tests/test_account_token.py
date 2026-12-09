import json
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier, Event

import httpx
import pytest
from account_contracts import bind_route
from pydantic import ValidationError

from wechat_sdk_python.channels import ChannelsClient
from wechat_sdk_python.core import (
    MemoryTokenStore,
    WeChatAPIError,
    WeChatTransportError,
)
from wechat_sdk_python.miniapp import MiniAppClient
from wechat_sdk_python.official_account import OfficialAccountClient
from wechat_sdk_python.official_account.api.base import BaseAPI
from wechat_sdk_python.official_account.api.web_dev.access import AccessAPI
from wechat_sdk_python.store import StoreClient


@pytest.mark.parametrize(
    ("client_type", "method"),
    [
        (OfficialAccountClient, "base.get_callback_ip"),
        (MiniAppClient, "open_api_mgnt.get_callback_ip"),
        (ChannelsClient, "basic.get_callback_ip"),
        (StoreClient, "talent.basics.get_callback_ip"),
    ],
)
def test_business_requests_fetch_reuse_and_renew(client_type, method, monkeypatch):
    now = 1000
    issued = []
    seen = []
    monkeypatch.setattr("wechat_sdk_python.core.session.time", lambda: now)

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
        call = bind_route(client, method)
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
        AccessAPI(client).sns_access_token("code")
        client.token_store.set("access_token", "external")
        BaseAPI(client).get_callback_ip()
        with pytest.raises(ValidationError):
            BaseAPI(client).get_callback_ip(access_token="explicit")
        assert client.get_access_token() == "external"
    assert seen == [None, "external"]


def test_concurrent_token_requests_and_shared_account_cache():
    issued = []
    store = MemoryTokenStore()
    start = Barrier(4)
    duplicate = Event()

    def handler(request):
        appid = json.loads(request.content)["appid"]
        issued.append(appid)
        if appid == "a":
            if issued.count("a") > 1:
                duplicate.set()
            duplicate.wait(timeout=0.2)
        return httpx.Response(
            200, json={"access_token": appid + "-token", "expires_in": 7200}
        )

    with httpx.Client(transport=httpx.MockTransport(handler)) as http:

        def client(appid):
            return OfficialAccountClient(
                app_id=appid, secret_id="s", token_store=store, http_client=http
            )

        clients = [client("a"), client("a")]

        def read(i):
            start.wait(timeout=5)
            return clients[i % len(clients)].get_access_token()

        with ThreadPoolExecutor(max_workers=4) as pool:
            assert list(pool.map(read, range(4))) == ["a-token"] * 4
        assert client("a").get_access_token() == "a-token"
        assert client("b").get_access_token() == "b-token"
    assert issued == ["a", "b"]


@pytest.mark.parametrize(
    "client_type,resource",
    [
        (OfficialAccountClient, "base.get_callback_ip"),
        (MiniAppClient, "open_api_mgnt.get_callback_ip"),
        (ChannelsClient, "basic.get_callback_ip"),
        (StoreClient, "talent.basics.get_callback_ip"),
    ],
)
def test_account_resources_reject_token_from_http_defaults(client_type, resource):
    def handle(req):
        assert req.url.params["access_token"] == "explicit"
        return httpx.Response(200, json={})

    with httpx.Client(
        params={"access_token": "default"}, transport=httpx.MockTransport(handle)
    ) as http:
        client = client_type(app_id="a", secret_id="s", http_client=http)
        with pytest.raises(ValueError, match="access_token"):
            bind_route(client, resource)()
        assert client.request("GET", "/raw", params={"access_token": "explicit"}) == {}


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
            BaseAPI(client).get_callback_ip()
        assert client.get_access_token() == "ok"


@pytest.mark.parametrize(
    "client_type", [OfficialAccountClient, MiniAppClient, ChannelsClient, StoreClient]
)
@pytest.mark.parametrize("code", [40001, "40014", 42001])
def test_rejected_global_token_expires_without_replaying_request(client_type, code):
    issued = []
    sent = []

    def handler(request):
        if request.url.path == "/cgi-bin/stable_token":
            issued.append(f"token-{len(issued)}")
            return httpx.Response(
                200, json={"access_token": issued[-1], "expires_in": 7200}
            )
        sent.append(request.url.params["access_token"])
        return httpx.Response(200, json={"errcode": code if len(sent) == 1 else 0})

    with httpx.Client(transport=httpx.MockTransport(handler)) as http:
        client = client_type(app_id="a", secret_id="s", http_client=http, max_retries=2)
        with pytest.raises(WeChatAPIError) as exc:
            client.request("POST", "/business")
        assert exc.value.code == int(code)
        assert sent == issued == ["token-0"]
        client.request("POST", "/business")
        assert sent == issued == ["token-0", "token-1"]


def test_manual_invalidation_clears_only_current_account_and_fetches_lazily():
    issued = []
    store = MemoryTokenStore()

    def handler(request):
        appid = json.loads(request.content)["appid"]
        issued.append(appid)
        return httpx.Response(
            200, json={"access_token": f"{appid}-{len(issued)}", "expires_in": 7200}
        )

    with httpx.Client(transport=httpx.MockTransport(handler)) as http:

        def client(appid):
            return OfficialAccountClient(
                app_id=appid, secret_id="s", token_store=store, http_client=http
            )

        a, b = client("a"), client("b")
        assert a.get_access_token() == "a-1"
        assert b.get_access_token() == "b-2"
        store.set("access_token", "external")
        a.invalidate_access_token()
        a.invalidate_access_token()
        assert b.get_access_token() == "b-2"
        assert issued == ["a", "b"]
        assert client("a").get_access_token() == "a-3"


@pytest.mark.parametrize(
    "options,code,rotate,expected",
    [
        ({}, 40014, False, None),
        ({}, 42001, True, "replacement"),
        ({}, 45009, False, "stored"),
        ({"params": {"access_token": "stored"}}, 40001, False, "stored"),
        ({"inject_access_token": False}, 42001, False, "stored"),
        ({"response_decoder": lambda response: response.content}, 40001, False, None),
    ],
)
def test_invalidation_matches_injected_token_and_wechat_errcode(
    options, code, rotate, expected
):
    store = MemoryTokenStore()
    store.set("access_token", "stored")

    def handler(request):
        if rotate:
            store.set("access_token", "replacement")
        return httpx.Response(200, json={"errcode": code})

    with httpx.Client(transport=httpx.MockTransport(handler)) as http:
        client = OfficialAccountClient(token_store=store, http_client=http)
        with pytest.raises(WeChatAPIError) as exc:
            client.request("GET", "/business", **options)
        assert exc.value.code == code
        assert store.get("access_token") == expected


def test_legacy_store_discards_stable_token_using_get_and_set():
    class Store(dict):
        set = dict.__setitem__

    store = Store()
    responses = iter(["old", "new"])

    def handler(request):
        if request.url.path == "/cgi-bin/stable_token":
            return httpx.Response(
                200, json={"access_token": next(responses), "expires_in": 7200}
            )
        return httpx.Response(200, json={"errcode": 42001})

    with httpx.Client(transport=httpx.MockTransport(handler)) as http:
        client = MiniAppClient(
            app_id="a", secret_id="s", token_store=store, http_client=http
        )
        with pytest.raises(WeChatAPIError):
            client.request("GET", "/business")
        assert client.get_access_token() == "new"
