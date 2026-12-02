import json
import traceback

import httpx
import pytest
from pydantic import ValidationError

from wechat_sdk import WeChatAPIError, WeChatTransportError
from wechat_sdk.core import MemoryTokenStore
from wechat_sdk.official_account import OfficialAccountClient
from wechat_sdk.official_account.api.api_manage import APIManageAPI
from wechat_sdk.official_account.api.base import BaseAPI
from wechat_sdk.official_account.api.custom_menu import CustomMenuAPI
from wechat_sdk.open_platform import OpenPlatformClient


def make_client(handler):
    return httpx.Client(
        base_url="https://api.weixin.qq.com/", transport=httpx.MockTransport(handler)
    )


def test_request_passes_parameters_and_returns_json():
    def handler(request):
        assert request.url.path == "/example"
        assert request.url.params["access_token"] == "test-token"
        return httpx.Response(200, json={"errcode": 0, "value": "ok"})

    with make_client(handler) as http_client:
        with OpenPlatformClient(http_client=http_client) as client:
            assert client.request(
                "GET", "/example", params={"access_token": "test-token"}
            ) == {
                "errcode": 0,
                "value": "ok",
            }
        assert not http_client.is_closed


@pytest.mark.parametrize("code", [0, "0"])
def test_success_preserves_original_errcode(code):
    payload = {"errcode": code, "errmsg": "ok"}
    with make_client(lambda request: httpx.Response(200, json=payload)) as http:
        assert (
            OfficialAccountClient(http_client=http).request(
                "POST", "/", inject_access_token=False
            )
            == payload
        )


@pytest.mark.parametrize(
    ("wire_code", "expected"),
    [(40001, 40001), ("40001", 40001), ("-1", -1), ("INVALID", "INVALID")],
)
def test_api_error_exposes_code_and_message(wire_code, expected):
    with make_client(
        lambda request: httpx.Response(
            200, json={"errcode": wire_code, "errmsg": "bad token"}
        )
    ) as http_client:
        with pytest.raises(WeChatAPIError) as exc:
            OpenPlatformClient(http_client=http_client).request("GET", "/example")
    assert exc.value.code == expected
    assert exc.value.message == "bad token"


@pytest.mark.parametrize(
    "response",
    [
        httpx.Response(500),
        httpx.Response(200, text="invalid"),
        httpx.Response(200, json=[]),
    ],
)
def test_invalid_responses_raise_transport_error(response):
    with make_client(lambda request: response) as http_client:
        with pytest.raises(WeChatTransportError):
            OpenPlatformClient(http_client=http_client).request("GET", "/example")


def test_owned_client_is_closed():
    client = OpenPlatformClient()
    with client:
        pass
    assert client._client.is_closed


@pytest.mark.parametrize("failure", ["HTTP 503", "ReadTimeout"])
@pytest.mark.parametrize(
    ("method", "path", "options", "credential"),
    [
        ("GET", "/cgi-bin/token", {"params": {"secret": "test-secret"}}, "test-secret"),
        (
            "GET",
            "/cgi-bin/menu/get",
            {"params": {"access_token": "test-at"}},
            "test-at",
        ),
        (
            "POST",
            "/cgi-bin/clear_quota/v2",
            {"json": {"appsecret": "test-as"}},
            "test-as",
        ),
    ],
)
def test_transport_traceback_excludes_credentials(
    failure, method, path, options, credential
):

    def handler(request):
        if failure == "ReadTimeout":
            raise httpx.ReadTimeout(
                f"{request.url} {request.content!r}", request=request
            )
        return httpx.Response(503)

    with make_client(handler) as http:
        with pytest.raises(WeChatTransportError) as exc:
            OfficialAccountClient(http_client=http).request(
                method, path, inject_access_token=False, **options
            )
    error = exc.value
    trace = "".join(traceback.format_exception(type(error), error, error.__traceback__))
    assert failure in str(error)
    assert credential not in trace
    assert error.__cause__ is None
    assert error.__context__ is None


def test_appsecret_quota_reset_uses_json_and_submits_once_on_failure():
    store = MemoryTokenStore()
    store.set("access_token", "stored-token")
    payload = {"appid": "example-app", "appsecret": "example-secret"}
    calls = []

    def handler(request):
        calls.append((request.method, request.url.path))
        assert request.url.query == b""
        assert request.headers["Content-Type"] == "application/json"
        assert json.loads(request.content) == payload
        return httpx.Response(503)

    with make_client(handler) as http:
        client = OfficialAccountClient(
            http_client=http,
            token_store=store,
            max_retries=2,
            app_id=payload["appid"],
            secret_id=payload["appsecret"],
        )
        with pytest.raises(WeChatTransportError):
            APIManageAPI(client).clear_quota_by_app_secret()
    assert calls == [("POST", "/cgi-bin/clear_quota/v2")]


@pytest.mark.parametrize("failure", ["HTTP 503", "ReadTimeout"])
def test_delete_menu_submits_only_once(failure):
    calls = []

    def handler(request):
        calls.append((request.method, request.url.path))
        if failure == "ReadTimeout":
            raise httpx.ReadTimeout("response lost", request=request)
        return httpx.Response(503)

    with make_client(handler) as http:
        client = OfficialAccountClient(http_client=http, max_retries=2)
        client.token_store.set("access_token", "example")
        with pytest.raises(WeChatTransportError):
            CustomMenuAPI(client).delete_menu()
    assert calls == [("GET", "/cgi-bin/menu/delete")]


def test_account_credentials_stay_with_each_client_on_a_shared_transport():
    seen = []

    def capture(request):
        seen.append(
            (
                request.url.host,
                request.url.params["appid"],
                request.url.params["secret"],
            )
        )
        return httpx.Response(200, json={"access_token": "token", "expires_in": 7200})

    with httpx.Client(
        base_url="https://transport.test", transport=httpx.MockTransport(capture)
    ) as http:
        first = OfficialAccountClient(http_client=http, app_id="first", secret_id="one")
        second = OfficialAccountClient(
            http_client=http, app_id="second", secret_id="two"
        )
        BaseAPI(first).get_access_token()
        BaseAPI(second).get_access_token()
        with pytest.raises(ValidationError):
            BaseAPI(first).get_access_token(appid="second", secret="two")
        with pytest.raises(ValueError, match="secret_id"):
            BaseAPI(
                OfficialAccountClient(http_client=http, app_id="first")
            ).get_access_token()
        assert seen == [
            ("api.weixin.qq.com", "first", "one"),
            ("api.weixin.qq.com", "second", "two"),
        ]


def test_api_class_selects_the_domain_and_rejects_url_overrides():
    from wechat_sdk.official_account.api.base import BaseAPI

    class CustomAPI(BaseAPI):
        BASE_URL = "https://custom.test"

    seen = []

    def capture(request):
        seen.append(str(request.url))
        return httpx.Response(200, json={"ip_list": []})

    with make_client(capture) as http:
        client = OfficialAccountClient(http_client=http)
        client.token_store.set("access_token", "stored")
        api = CustomAPI(client)
        api.get_callback_ip()
        for path in ("https://other.test/resource", "//other.test/resource"):
            with pytest.raises(ValueError):
                api._request("GET", path)
            with pytest.raises(ValueError):
                client.request("GET", path)
    assert seen == ["https://custom.test/cgi-bin/getcallbackip?access_token=stored"]


def test_request_passes_response_and_context_to_result_handler():
    class RecordingClient(OpenPlatformClient):
        def _handle_result(
            self, res, method=None, url=None, result_processor=None, **kwargs
        ):
            seen.append((res, method, url.path, result_processor))
            return super()._handle_result(res, method, url, result_processor, **kwargs)

    seen = []
    response = httpx.Response(200, json={"value": 42})
    with make_client(lambda _: response) as http:
        client = RecordingClient(http_client=http)

        def processor(data):
            return data["value"]

        assert client.request("GET", "/example", result_processor=processor) == 42
    assert seen == [(response, "GET", "/example", processor)]


def test_result_processor_only_receives_successful_download_after_retry():
    attempts = []
    received = []
    responses = iter(
        [
            httpx.Response(503),
            httpx.Response(200, content=b"file"),
            httpx.Response(200, json={"errcode": 40001}),
        ]
    )

    def respond(request):
        attempts.append(request)
        return next(responses)

    with make_client(respond) as http:
        client = OpenPlatformClient(http_client=http, max_retries=2)
        assert (
            client.request(
                "GET", "/file", allow_binary=True, result_processor=received.append
            )
            is None
        )
        with pytest.raises(WeChatAPIError):
            client.request(
                "GET", "/file", allow_binary=True, result_processor=received.append
            )
    assert received == [b"file"]
    assert len(attempts) == 3


def test_processor_exception_does_not_replay_successful_request():
    from wechat_sdk import WeChatNetworkError

    calls = []
    error = WeChatNetworkError("processor failed")

    def fail(data):
        calls.append(data)
        raise error

    with make_client(lambda _: httpx.Response(200, json={})) as http:
        client = OpenPlatformClient(http_client=http, max_retries=2)
        with pytest.raises(WeChatNetworkError) as caught:
            client.request("GET", "/example", result_processor=fail)
    assert caught.value is error
    assert calls == [{}]
