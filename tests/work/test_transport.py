"""Cover retry policy, ownership, decoding and validation before I/O."""

import asyncio
import json

import httpx
import pytest
from pydantic import ValidationError

from wechat_sdk_python.core.api import trusted_download_url
from wechat_sdk_python.work import (
    WorkAPIError,
    WorkClient,
    WorkNetworkError,
    WorkSystemError,
)
from wechat_sdk_python.work.api.agent import AgentAPI
from wechat_sdk_python.work.api.media import MediaAPI
from wechat_sdk_python.work.api.message import MessageAPI
from wechat_sdk_python.work.api.webhook import WebhookAPI


@pytest.mark.parametrize(
    "path",
    [
        "https://example.invalid/x",
        "//example.invalid",
        "/path#fragment",
        "/path\\x",
        "bad",
        "/a\nb",
    ],
)
def test_paths(path):
    """Reject malformed routes before credentials or HTTP.

    Args:
        path: Invalid address.
    """
    with WorkClient() as app, pytest.raises(ValueError):
        app.request("GET", path)


@pytest.mark.parametrize(
    "value",
    [
        "https://badqpic.cn/x",
        "https://qpic.cn.fake.example/x",
        "https://identity@file.qpic.cn/x",
        "http://file.qpic.cn/x",
        "https://file.qpic.cn:8081/",
        "https://file.qpic.cn/a#fragment",
        "https://file.qpic.cn/\n",
    ],
)
def test_downloads(value):
    """Check scheme, origin, userinfo, port, fragment and control characters.

    Args:
        value: Unsafe attachment link.
    """
    assert not trusted_download_url(value, (), ("qpic.cn",))
    assert trusted_download_url("https://wework.qpic.cn/a", (), ("qpic.cn",))


def test_error_order():
    """Check transport status, WeCom status and processor ordering."""
    replies = iter(
        [
            httpx.Response(403, json={"errcode": "48002", "errmsg": "denied"}),
            httpx.Response(503, json={"errcode": -1, "errmsg": "busy"}),
            httpx.Response(200, json=[]),
            httpx.Response(200, json={"errcode": True}),
            httpx.Response(502, text="gateway"),
            httpx.Response(200, json={"errcode": "0", "nested": {"errcode": 123}}),
        ]
    )
    results = []
    with httpx.Client(transport=httpx.MockTransport(lambda _: next(replies))) as http:
        with WorkClient(http_client=http, max_retries=1) as app:
            for error in [
                WorkAPIError,
                WorkSystemError,
                WorkSystemError,
                WorkSystemError,
            ]:
                with pytest.raises(error):
                    app.request("GET", "/example", result_processor=results.append)
            assert not results
            app.request("GET", "/example", result_processor=results.append)
            assert results == [{"errcode": "0", "nested": {"errcode": 123}}]


def test_processor_error():
    """Never replay a request when the caller's processor fails."""
    calls = []

    def process(data):
        """Simulate a failure after a successful request.

        Args:
            data: Parsed input.
        """
        calls.append(data)
        raise WorkNetworkError("processor")

    with httpx.Client(
        transport=httpx.MockTransport(lambda _: httpx.Response(200, json={}))
    ) as http:
        with (
            WorkClient(http_client=http, max_retries=3) as app,
            pytest.raises(WorkNetworkError),
        ):
            app.request("GET", "/ok", result_processor=process)
    assert calls == [{}]


@pytest.mark.parametrize(
    "path",
    [
        "/cgi-bin/miniprogram/jscode2session",
        "/cgi-bin/service/miniprogram/jscode2session",
        "/cgi-bin/department/delete",
        "/cgi-bin/school/user/delete_student",
        "/cgi-bin/user/authsucc",
    ],
)
def test_no_replay(path):
    """Enforce low-level call restrictions without the resource wrapper.

    Args:
        path: A GET with side effects.
    """
    seen = []

    def timeout(request):
        """Record each attempt and time out.

        Args:
            request: Attempted HTTP call.
        """
        seen.append(request)
        raise httpx.ReadTimeout("sensitive string", request=request)

    with httpx.Client(transport=httpx.MockTransport(timeout)) as http:
        with WorkClient(http_client=http, max_retries=2) as app:
            for call in [app.request, app.arequest]:
                with pytest.raises(WorkNetworkError) as exc:
                    result = call("GET", path, params={"js_code": "test-code"})
                    if asyncio.iscoroutine(result):
                        asyncio.run(result)
                assert "sensitive" not in str(exc.value) and "test-code" not in str(
                    exc.value
                )
    assert len(seen) == 2


def test_untrusted_inputs():
    """Reject invalid arguments before dispatch, including conflicting aliases."""
    with WorkClient() as client:
        with pytest.raises(ValueError):
            client.request("GET", "/example", follow_redirects=True)
        with pytest.raises(ValueError, match="must match"):
            MessageAPI(client).send(
                msg_type="image", msgtype="text", agent_id=1, to_user="member", image={}
            )
        with pytest.raises(ValidationError):
            MessageAPI(client).send(
                msg_type="text", agent_id="1", to_user="member", text={}
            )
        with pytest.raises(ValidationError):
            WebhookAPI(client).send(key="target", msg_type="text")
        with pytest.raises(ValueError):
            MediaAPI(client).upload(media_type="file", media=("bad\nname", b"file"))


def test_nested_extensions():
    """Preserve zero, false, explicit nested null and unmodelled wire names."""
    sent = []

    def check(request):
        """Record a validated payload.

        Args:
            request: Outgoing request.

        Returns:
            Successful status.
        """
        sent.append(json.loads(request.content))
        return httpx.Response(200, json={"errcode": 0})

    with httpx.Client(transport=httpx.MockTransport(check)) as http:
        with WorkClient(http_client=http) as client:
            client.token_store.set("access_token", "stored")
            AgentAPI(client).replace_group(
                reset=True, extension={"foo_bar": [False, 0, None]}
            )
    assert sent == [{"reset": True, "extension": {"foo_bar": [False, 0, None]}}]


def test_cancel_pool():
    """Close owned connections after a cancelled async request."""

    async def scenario():
        """Cancel during the HTTPX request event."""
        started = asyncio.Event()

        async def stop(request):
            """Suspend before contacting the transport.

            Args:
                request: Prepared request.
            """
            started.set()
            await asyncio.Event().wait()

        async with WorkClient() as client:
            pool = client._async_client
            pool.event_hooks["request"].append(stop)
            task = asyncio.create_task(client.arequest("GET", "/cancel"))
            await asyncio.wait_for(started.wait(), 5)
            task.cancel()
            with pytest.raises(asyncio.CancelledError):
                await task
            with pytest.raises(RuntimeError, match="aclose"):
                client.close()
        assert pool.is_closed and client._client.is_closed

    asyncio.run(scenario())


def test_resource_credentials_and_origin():
    """Reject overrides before requesting a credential or using the transport."""

    class OtherAPI(MessageAPI):
        """Declare an unrelated request host."""

        BASE_URL = "https://example.invalid/"

    with WorkClient() as client:
        with pytest.raises(ValueError, match="origin"):
            OtherAPI(client)._request("GET", "/example")
        with pytest.raises(ValueError, match="credentials"):
            MessageAPI(client)._request(
                "GET", "/example", params={"access_token": "wrong"}
            )
    with httpx.Client(params={"provider_access_token": "wrong"}) as pool:
        with (
            WorkClient(http_client=pool) as client,
            pytest.raises(ValueError, match="credentials"),
        ):
            MessageAPI(client)._request("GET", "/example")


def test_async_upload_io():
    """Read both payment image headers and nonseekable uploads off the event loop."""
    import threading

    from wechat_sdk_python.work.aio_api.media import MediaAPI as AsyncMediaAPI
    from wechat_sdk_python.work.aio_api.mini_app_pay import MiniAppPayAPI

    reads = []
    png = b"\x89PNG\r\n\x1a\n" + b"test"

    class Source:
        """Represent a nonseekable stream."""

        def read(self):
            """Track which thread handles blocking I/O.

            Returns:
                bytes: Image bytes for the upload.
            """
            reads.append(threading.get_ident())
            return png

    async def upload():
        """Run uploads with a native async HTTP transport."""
        async with httpx.AsyncClient(transport=httpx.MockTransport(reply)) as pool:
            async with WorkClient(async_http_client=pool) as client:
                client.token_store.set("access_token", "token")
                await MiniAppPayAPI(client).upload_image(media=Source())
                await AsyncMediaAPI(client).upload(media_type="image", media=Source())

    def reply(request):
        """Check the multipart envelope.

        Args:
            request: File upload prepared by the resource.

        Returns:
            httpx.Response: A successful response with the media identifier.
        """
        assert png in request.content and b"filelength=12" in request.content
        return httpx.Response(200, json={"media_id": "ok"})

    asyncio.run(upload())
    assert len(reads) == 2 and threading.get_ident() not in reads
