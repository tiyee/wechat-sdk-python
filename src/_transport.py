"""HTTP session lifetime and failure handling shared by module clients."""

import asyncio
import json
from collections.abc import AsyncIterable, Iterable
from contextlib import AsyncExitStack
from inspect import iscoroutinefunction
from typing import Any, Callable, NoReturn, Optional, TypeVar

import httpx

from .core.client import BaseWeChatClient
from .core.exceptions import (
    ClientException,
    WeChatNetworkError,
    WeChatSystemError,
    _original_request,
)
from .core.response_decoder import decode_media

ClientT = TypeVar("ClientT", bound="ClientSession")
GATEWAY_STATUSES = (502, 503, 504)


class ClientSession(BaseWeChatClient):
    """Manage the module client's connection pool and response context."""

    system_error: type[WeChatSystemError]

    def __init__(self, *, async_http_client=None, **options):
        super().__init__(**options)
        self._async_http = async_http_client
        self._async_pools = None
        self._closed = False
        self._owns_client = self.http_client is None
        self._client = (
            self.http_client
            if self.http_client is not None
            else httpx.Client(timeout=self.timeout)
        )

    def _ensure_open(self):
        if self._closed:
            raise RuntimeError("Client is closed")

    def _new_async_pool(self, **options):
        client = httpx.AsyncClient(timeout=self.timeout, **options)
        if self._async_pools is None:
            self._async_pools = AsyncExitStack()
        self._async_pools.push_async_callback(client.aclose)
        return client

    @property
    def _async_client(self):
        self._ensure_open()
        if self._async_http is None:
            if self.http_client is not None:
                return self.http_client
            self._async_http = self._new_async_pool()
        return self._async_http

    async def aclose(self) -> None:
        try:
            if self._async_pools is not None:
                await self._async_pools.aclose()
        finally:
            self._async_pools = None
            self.close()

    async def __aenter__(self: ClientT) -> ClientT:
        return self

    async def __aexit__(self, *args: object) -> None:
        await self.aclose()

    def _require_credential(self, name: str) -> str:
        value = getattr(self, name)
        if not value:
            raise ValueError(f"Configure {name} on the client")
        return value

    def _handle_result(
        self, res, method=None, url=None, result_processor=None, **kwargs
    ):
        """处理 HTTP 响应，在协议校验成功后将解码结果交给可选的单参数回调。"""
        if url is None:
            try:
                url = res.url
            except RuntimeError:
                # Standalone HTTPX responses may have no associated request.
                pass
        path = httpx.URL(url).path if url is not None else ""
        try:
            data = self._parse_response(res, path, **kwargs)
            if isinstance(data, bytes):
                token_options = (
                    {"managed_token": kwargs["managed_token"]}
                    if kwargs.get("managed_token") is not None
                    else {}
                )
                self._check_file_error(data, res.status_code, **token_options)
            return data if result_processor is None else result_processor(data)
        except ClientException as exc:
            if exc.client is None:
                exc._set_context(self, None, res)
            raise

    def _decode_body(
        self,
        response: httpx.Response,
        *,
        allow_binary: bool = False,
        allow_csv: bool = False,
        response_decoder: Optional[Callable[[httpx.Response], Any]] = None,
    ) -> Any:
        try:
            if response_decoder is not None:
                return response_decoder(response)
            if response.is_success and (allow_binary or allow_csv):
                return decode_media(self.system_error, response, allow_csv)
            return self.response_decoder.json(response)
        except ValueError:
            return None

    def _check_file_error(self, content: bytes, status: int, **options) -> None:
        """下载接口有时会用文件的 Content-Type 返回 JSON 错误。"""
        if not content.removeprefix(b"\xef\xbb\xbf").lstrip().startswith(b"{"):
            return
        try:
            data = json.loads(content)
        except ValueError:
            return
        self._check_errcode(data, status, **options)

    def _check_errcode(self, data, status):
        """顶层 errcode 非空且非零时，抛出当前模块的微信异常。"""
        code = data.get("errcode")
        if code is None or (isinstance(code, str) and not code.strip()):
            return
        self._check_error_code(code, data.get("errmsg", ""), status)

    def _check_error_code(self, code, message, status: int) -> None:
        if isinstance(code, str):
            try:
                code = int(code)
            except ValueError:
                pass  # Preserve nonnumeric API codes on the exception.
        if code != 0:
            raise_api_error(self, code, message, status)

    def _exchange(self, asynchronous, handle_response, send, *args, **kwargs):
        if asynchronous:
            return self._async_exchange(handle_response, send, *args, **kwargs)
        return handle_response(send_http(self, send, *args, **kwargs))

    async def _async_exchange(self, handle_response, send, *args, **kwargs):
        response = await async_send_http(self, send, *args, **kwargs)
        return handle_response(response)

    def close(self) -> None:
        if self._async_pools is not None:
            raise RuntimeError(
                "Use await client.aclose() to close the async connection pool"
            )
        self._closed = True
        if self._owns_client:
            self._client.close()

    def __enter__(self: ClientT) -> ClientT:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()


def send_http(
    client, send: Callable[..., httpx.Response], *args, **kwargs
) -> httpx.Response:
    try:
        return send(*args, **kwargs)
    except (httpx.HTTPError, ValueError) as exc:
        error = _http_error(client, exc)
    # Raise outside the handler so credentials in the original exception stay private.
    raise error


async def _run_sync_io(call, *args, **kwargs):
    # A thread cannot be cancelled mid-read. Keep the caller's upload stream
    # and connection pool alive until the synchronous operation releases them.
    task = asyncio.create_task(asyncio.to_thread(call, *args, **kwargs))
    try:
        return await asyncio.shield(task)
    except asyncio.CancelledError:
        await asyncio.gather(task, return_exceptions=True)
        raise


async def _async_chunks(chunks):
    iterator = iter(chunks)
    end = object()
    while (chunk := await _run_sync_io(next, iterator, end)) is not end:
        yield chunk


async def async_send_http(client, send, *args, **kwargs):
    try:
        if iscoroutinefunction(send):
            content = kwargs.get("content")
            if isinstance(content, Iterable) and not isinstance(
                content, (str, bytes, AsyncIterable)
            ):
                # WeCom multipart bodies and caller-supplied streams yield sync chunks.
                kwargs["content"] = _async_chunks(content)
            return await send(*args, **kwargs)
        # Honor a caller-supplied synchronous HTTP or merchant TLS transport.
        return await _run_sync_io(send, *args, **kwargs)
    except (httpx.HTTPError, ValueError) as exc:
        error = _http_error(client, exc)
    # Raise outside the handler so credentials in the original exception stay private.
    raise error


def _http_error(client, exc):
    if isinstance(
        exc,
        (
            httpx.NetworkError,
            httpx.TimeoutException,
            httpx.RemoteProtocolError,
            httpx.ProxyError,
        ),
    ):
        return client.network_error(
            f"WeChat request failed ({type(exc).__name__})",
            client=client,
            request=_original_request(exc),
        )
    return client.system_error(
        f"WeChat request failed ({type(exc).__name__})",
        client=client,
        request=_original_request(exc) if isinstance(exc, httpx.HTTPError) else None,
        response=exc.response if isinstance(exc, httpx.HTTPStatusError) else None,
    )


def _retry_count(client, method, url, allow_retry):
    retries = (
        client.max_retries if allow_retry and method.upper() in {"GET", "HEAD"} else 0
    )
    if retries:
        # These GETs delete menus or consume a single-use OAuth code.
        if url.path.rstrip("/").endswith(
            (
                "/cgi-bin/menu/delete",
                "/sns/oauth2/access_token",
                "/sns/jscode2session",
                "/miniprogram/jscode2session",
            )
        ):
            retries = 0
    return retries


def send_with_retries(client, method, url, handle_response, *, allow_retry, **kwargs):
    retries = _retry_count(client, method, url, allow_retry)
    for attempt in range(retries + 1):
        response = None
        try:
            response = send_http(
                client,
                client._client.request,
                method,
                url,
                follow_redirects=False,
                **kwargs,
            )
            return handle_response(response)
        except WeChatNetworkError:
            # A processor handling a successful reply can raise its own error.
            # Only a send failure or a gateway response can replay this request.
            if attempt == retries or (
                response is not None and response.status_code not in GATEWAY_STATUSES
            ):
                raise


async def async_send_with_retries(
    client, method, url, handle_response, *, allow_retry, **kwargs
):
    retries = _retry_count(client, method, url, allow_retry)
    for attempt in range(retries + 1):
        response = None
        try:
            response = await async_send_http(
                client,
                client._async_client.request,
                method,
                url,
                follow_redirects=False,
                **kwargs,
            )
            return handle_response(response)
        except WeChatNetworkError:
            # A processor handling a successful reply can raise its own error.
            # Only a send failure or a gateway response can replay this request.
            if attempt == retries or (
                response is not None and response.status_code not in GATEWAY_STATUSES
            ):
                raise


def raise_http_error(client, status: int) -> NoReturn:
    error = client.network_error if status in GATEWAY_STATUSES else client.system_error
    raise error(f"WeChat request failed (HTTP {status})", status_code=status)


def check_unsigned_gateway(
    client, response: httpx.Response, header_prefix: str
) -> None:
    # A gateway may return its own unsigned page. Trust only the HTTP status;
    # any reply carrying platform signature headers still requires verification.
    if response.status_code in GATEWAY_STATUSES and not any(
        name.startswith(header_prefix) for name in response.headers
    ):
        raise_http_error(client, response.status_code)


def raise_api_error(client, code, message, status: int) -> NoReturn:
    if not isinstance(code, (int, str)) or isinstance(code, bool):
        raise client.system_error("Invalid WeChat error code", status_code=status)
    error = client.system_error if code in client.system_codes else client.api_error
    raise error(code=code, message=str(message), status_code=status)
