import httpx
import pytest

from wechat_sdk import (
    ClientException,
    WeChatBusinessError,
    WeChatNetworkError,
    WeChatSystemError,
    WeChatTransportError,
)
from wechat_sdk.channels import ChannelsClient
from wechat_sdk.channels.exceptions import (
    ChannelsAPIError,
    ChannelsSystemError,
    ChannelsTransportError,
)
from wechat_sdk.miniapp import MiniAppClient
from wechat_sdk.miniapp.api.ad import AdAPI
from wechat_sdk.miniapp.api.city_service import CityServiceAPI
from wechat_sdk.miniapp.api.immediate_delivery import ImmediateDeliveryAPI
from wechat_sdk.miniapp.exceptions import (
    MiniAppAPIError,
    MiniAppSystemError,
    MiniAppTransportError,
)
from wechat_sdk.official_account import OfficialAccountClient
from wechat_sdk.official_account.exceptions import (
    OfficialAccountAPIError,
    OfficialAccountSystemError,
    OfficialAccountTransportError,
)
from wechat_sdk.open_platform import OpenPlatformClient
from wechat_sdk.open_platform.exceptions import (
    OpenPlatformAPIError,
    OpenPlatformSystemError,
    OpenPlatformTransportError,
)
from wechat_sdk.store import StoreClient
from wechat_sdk.store.exceptions import (
    StoreAPIError,
    StoreSystemError,
    StoreTransportError,
)
from wechat_sdk.work.client import WorkClient
from wechat_sdk.work.exceptions import WorkAPIError, WorkSystemError, WorkTransportError


@pytest.mark.parametrize(
    "client_type, api_error, transport_error, system_error",
    [
        (MiniAppClient, MiniAppAPIError, MiniAppTransportError, MiniAppSystemError),
        (
            OfficialAccountClient,
            OfficialAccountAPIError,
            OfficialAccountTransportError,
            OfficialAccountSystemError,
        ),
        (ChannelsClient, ChannelsAPIError, ChannelsTransportError, ChannelsSystemError),
        (StoreClient, StoreAPIError, StoreTransportError, StoreSystemError),
        (WorkClient, WorkAPIError, WorkTransportError, WorkSystemError),
        (
            OpenPlatformClient,
            OpenPlatformAPIError,
            OpenPlatformTransportError,
            OpenPlatformSystemError,
        ),
    ],
)
def test_module_errors_preserve_business_and_http_details(
    client_type, api_error, transport_error, system_error
):
    responses = iter(
        [
            httpx.Response(
                403, json={"errcode": "40001", "errmsg": "invalid credential"}
            ),
            httpx.Response(502, text="upstream unavailable"),
            httpx.Response(200, json=[]),
            httpx.Response(503, json={"errcode": "-1", "errmsg": "system busy"}),
        ]
    )
    with httpx.Client(transport=httpx.MockTransport(lambda _: next(responses))) as http:
        client = client_type(http_client=http)
        with pytest.raises(api_error) as caught:
            client.request("GET", "/", inject_access_token=False)
        assert isinstance(caught.value, ClientException)
        assert isinstance(caught.value, WeChatBusinessError)
        assert caught.value.client is client
        assert caught.value.request is caught.value.response.request
        assert caught.value.response.json() == {
            "errcode": "40001",
            "errmsg": "invalid credential",
        }
        assert (caught.value.errcode, caught.value.errmsg) == (
            40001,
            "invalid credential",
        )
        assert (caught.value.code, caught.value.message, caught.value.status_code) == (
            40001,
            "invalid credential",
            403,
        )
        assert not caught.value.retryable
        for status, category in [(502, WeChatNetworkError), (200, system_error)]:
            with pytest.raises(transport_error) as caught:
                client.request("GET", "/", inject_access_token=False)
            assert isinstance(caught.value, WeChatTransportError)
            assert isinstance(caught.value, category)
            assert caught.value.retryable == (status == 502)
            assert caught.value.status_code == status
            assert caught.value.client is client
            assert caught.value.response.status_code == status
            assert caught.value.request is caught.value.response.request
        with pytest.raises(system_error) as caught:
            client.request("GET", "/", inject_access_token=False)
        assert isinstance(caught.value, WeChatSystemError)
        assert not isinstance(caught.value, WeChatBusinessError)
        assert (
            caught.value.code,
            caught.value.status_code,
            caught.value.retryable,
        ) == (-1, 503, False)


@pytest.mark.parametrize(
    "method, payload",
    [
        (
            lambda c: CityServiceAPI(c).elder_medical.city_service_get_msg_relation(
                "1", "user"
            ),
            {"err_code": "42", "err_msg": "denied"},
        ),
        (
            lambda c: ImmediateDeliveryAPI(
                c
            ).deliver_by_business.get_all_imme_delivery(),
            {"errcode": 0, "resultcode": 42, "resultmsg": "denied"},
        ),
        (lambda c: AdAPI(c).get_user_action_sets(), {"ret": 42, "message": "denied"}),
        (
            lambda c: AdAPI(c).get_user_action_sets(),
            {"ret": 0, "code": 42, "message": "denied"},
        ),
    ],
)
def test_miniapp_endpoint_error_formats(method, payload):
    with httpx.Client(
        transport=httpx.MockTransport(lambda _: httpx.Response(200, json=payload))
    ) as http:
        client = MiniAppClient(http_client=http)
        client.token_store.set("access_token", "stored")
        with pytest.raises(MiniAppAPIError) as caught:
            method(client)
        assert (caught.value.errcode, caught.value.errmsg) == (42, "denied")


@pytest.mark.parametrize(
    "fields", [{}, *({"errcode": v} for v in (None, "", " ", 0, "0"))]
)
def test_empty_and_zero_errcodes_reach_result_processor(fields):
    data = {**fields, "data": {"errcode": 42}}
    with httpx.Client(
        transport=httpx.MockTransport(lambda _: httpx.Response(200, json=data))
    ) as http:
        client = MiniAppClient(http_client=http)
        assert client.request(
            "GET",
            "/",
            inject_access_token=False,
            result_processor=lambda reply: reply["data"],
        ) == {"errcode": 42}


@pytest.mark.parametrize(
    "code, expected", [(42, 42), ("40013", 40013), ("DENIED", "DENIED")]
)
def test_errcode_precedes_result_processor_on_http_success(code, expected):
    with httpx.Client(
        transport=httpx.MockTransport(
            lambda _: httpx.Response(200, json={"errcode": code, "errmsg": "denied"})
        )
    ) as http:
        client = MiniAppClient(http_client=http)
        with pytest.raises(MiniAppAPIError) as caught:
            client.request(
                "GET",
                "/",
                inject_access_token=False,
                result_processor=lambda _: pytest.fail("processed an error response"),
            )
        assert (
            caught.value.errcode,
            caught.value.errmsg,
            caught.value.status_code,
        ) == (expected, "denied", 200)


def test_only_designated_endpoints_interpret_alternative_error_codes():
    data = {"code": "business-id", "resultcode": 42}
    with httpx.Client(
        transport=httpx.MockTransport(lambda _: httpx.Response(200, json=data))
    ) as http:
        assert (
            MiniAppClient(http_client=http).request(
                "GET", "/", inject_access_token=False
            )
            == data
        )


@pytest.mark.parametrize(
    "outcome, error, expected_calls",
    [
        (httpx.ConnectError("disconnected"), WeChatNetworkError, 3),
        (httpx.LocalProtocolError("bad request"), MiniAppSystemError, 1),
        (httpx.Response(503, json={"errcode": -1}), MiniAppSystemError, 1),
        (httpx.Response(503, json={"errcode": 40001}), WeChatBusinessError, 1),
    ],
)
def test_only_network_failures_consume_the_retry_budget(outcome, error, expected_calls):
    calls = []

    def respond(request):
        calls.append(request)
        if isinstance(outcome, Exception):
            raise outcome
        return outcome

    with httpx.Client(transport=httpx.MockTransport(respond)) as http:
        client = MiniAppClient(http_client=http, max_retries=2)
        with pytest.raises(error):
            client.request("GET", "/example", inject_access_token=False)
    assert len(calls) == expected_calls


def test_client_exception_supports_explicit_http_context():
    with OpenPlatformClient() as client:
        request = httpx.Request(
            "POST", "https://example.test/?access_token=private-token"
        )
        response = httpx.Response(400, request=request)
        error = ClientException(
            err_code=42,
            err_msg="invalid argument",
            client=client,
            request=request,
            response=response,
        )
        assert (
            (error.errcode, error.errmsg)
            == (error.err_code, error.err_msg)
            == (error.code, error.message)
            == (42, "invalid argument")
        )
        assert ClientException(errcode=42, errmsg="invalid argument").code == 42
        assert error.client is client
        assert error.request is request
        assert error.response is response
        assert error.status_code == 400
        assert "private-token" not in str(error)


def test_network_exception_keeps_final_request_without_a_response():
    sent = []

    def timeout(request):
        sent.append(request)
        raise httpx.ReadTimeout("response lost", request=request)

    with httpx.Client(transport=httpx.MockTransport(timeout)) as http:
        client = OpenPlatformClient(http_client=http, max_retries=1)
        with pytest.raises(WeChatNetworkError) as caught:
            client.request("GET", "/example")
    assert len(sent) == 2
    assert caught.value.client is client
    assert caught.value.request is sent[-1]
    assert (
        caught.value.response
        is caught.value.status_code
        is caught.value.errcode
        is None
    )


def test_standalone_error_response_without_request():
    response = httpx.Response(200, json={"errcode": -1, "errmsg": "busy"})
    with MiniAppClient() as client:
        with pytest.raises(ClientException) as caught:
            client._handle_result(response)
    assert caught.value.client is client
    assert caught.value.response is response
    assert caught.value.request is None
    assert (caught.value.errcode, caught.value.errmsg) == (-1, "busy")
