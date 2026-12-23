"""HTTP session lifetime and failure handling shared by module clients.

Attributes:
    GATEWAY_STATUSES: 按网关故障处理的 HTTP 状态码。
"""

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
    """Manage the module client's connection pool and response context.

    Attributes:
        system_error: 系统错误对应的异常类型。
    """

    system_error: type[WeChatSystemError]

    def __init__(self, *, async_http_client=None, **options):
        """配置同步连接和按需创建的异步连接池.

        Args:
            async_http_client: 供异步请求复用的 HTTP 客户端。
            **options: 超时、同步 HTTP 客户端、凭据存储和重试配置。
        """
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
        """检查客户端是否已关闭."""
        if self._closed:
            raise RuntimeError("Client is closed")

    def _new_async_pool(self, **options):
        """创建用于异步请求的连接池.

        Args:
            **options: 传递给下层调用的选项。

        Returns:
            新建的异步 HTTP 客户端。
        """
        client = httpx.AsyncClient(timeout=self.timeout, **options)
        if self._async_pools is None:
            self._async_pools = AsyncExitStack()
        self._async_pools.push_async_callback(client.aclose)
        return client

    @property
    def _async_client(self):
        """获取供异步请求使用的 HTTP 客户端.

        Returns:
            可复用的 HTTP 客户端。
        """
        self._ensure_open()
        if self._async_http is None:
            if self.http_client is not None:
                return self.http_client
            self._async_http = self._new_async_pool()
        return self._async_http

    async def aclose(self) -> None:
        """释放客户端持有的异步连接资源."""
        try:
            if self._async_pools is not None:
                await self._async_pools.aclose()
        finally:
            self._async_pools = None
            self.close()

    async def __aenter__(self: ClientT) -> ClientT:
        """进入异步上下文.

        Returns:
            ClientT: 当前客户端实例。
        """
        return self

    async def __aexit__(self, *args: object) -> None:
        """退出异步上下文并释放资源.

        Args:
            *args (object): 退出上下文时的异常类型、异常实例和回溯信息。
        """
        await self.aclose()

    def _require_credential(self, name: str) -> str:
        """读取调用所需的凭据，缺失时抛出异常.

        Args:
            name (str): 客户端上的凭据属性名。

        Returns:
            str: 已配置的非空凭据字符串。
        """
        value = getattr(self, name)
        if not value:
            raise ValueError(f"Configure {name} on the client")
        return value

    def _handle_result(
        self, res, method=None, url=None, result_processor=None, **kwargs
    ):
        """处理 HTTP 响应，在协议校验成功后将解码结果交给可选的单参数回调.

        Args:
            res: 原始 HTTP 响应。
            method: HTTP 请求方法。
            url: 请求地址。
            result_processor: 协议校验成功后调用的结果处理器。
            **kwargs: 传递给目标函数的关键字参数。

        Returns:
            解码数据或处理器的返回值。
        """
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
        """根据响应格式和接口选项解码正文.

        Args:
            response (httpx.Response): 原始 HTTP 响应。
            allow_binary (bool): 是否接受二进制响应。
            allow_csv (bool): 是否接受 CSV 账单或报表。
            response_decoder (Optional[Callable[[httpx.Response], Any]]): 将 HTTP 响应解码为业务数据的函数。

        Returns:
            Any: 按指定解码器或接口允许的正文格式解析出的数据。
        """
        try:
            if response_decoder is not None:
                return response_decoder(response)
            if response.is_success and (allow_binary or allow_csv):
                return decode_media(self.system_error, response, allow_csv)
            return self.response_decoder.json(response)
        except ValueError:
            return None

    def _check_file_error(self, content: bytes, status: int, **options) -> None:
        """下载接口有时会用文件的 Content-Type 返回 JSON 错误.

        Args:
            content (bytes): 响应正文。
            status (int): HTTP 状态码。
            **options: 传递给下层调用的选项。
        """
        if not content.removeprefix(b"\xef\xbb\xbf").lstrip().startswith(b"{"):
            return
        try:
            data = json.loads(content)
        except ValueError:
            return
        self._check_errcode(data, status, **options)

    def _check_errcode(self, data, status):
        """顶层 errcode 非空且非零时，抛出当前模块的微信异常.

        Args:
            data: 待处理的数据。
            status: HTTP 状态码。
        """
        code = data.get("errcode")
        if code is None or (isinstance(code, str) and not code.strip()):
            return
        self._check_error_code(code, data.get("errmsg", ""), status)

    def _check_error_code(self, code, message, status: int) -> None:
        """将非零错误码转换为微信接口异常.

        Args:
            code: 微信返回的错误码。
            message: 消息内容。
            status (int): HTTP 状态码。
        """
        if isinstance(code, str):
            try:
                code = int(code)
            except ValueError:
                pass  # Preserve nonnumeric API codes on the exception.
        if code != 0:
            raise_api_error(self, code, message, status)

    def _exchange(self, asynchronous, handle_response, send, *args, **kwargs):
        """按调用模式发送请求并交给响应处理函数.

        Args:
            asynchronous: 是否使用异步请求。
            handle_response: 处理 HTTP 响应的函数。
            send: 发送请求的函数。
            *args: 传递给目标函数的位置参数。
            **kwargs: 传递给目标函数的关键字参数。

        Returns:
            响应处理器的结果或相应的可等待对象。
        """
        if asynchronous:
            return self._async_exchange(handle_response, send, *args, **kwargs)
        return handle_response(send_http(self, send, *args, **kwargs))

    async def _async_exchange(self, handle_response, send, *args, **kwargs):
        """异步发送请求并处理响应.

        Args:
            handle_response: 处理 HTTP 响应的函数。
            send: 发送请求的函数。
            *args: 传递给目标函数的位置参数。
            **kwargs: 传递给目标函数的关键字参数。

        Returns:
            响应处理器的返回值。
        """
        response = await async_send_http(self, send, *args, **kwargs)
        return handle_response(response)

    def close(self) -> None:
        """关闭客户端持有的连接资源."""
        if self._async_pools is not None:
            raise RuntimeError(
                "Use await client.aclose() to close the async connection pool"
            )
        self._closed = True
        if self._owns_client:
            self._client.close()

    def __enter__(self: ClientT) -> ClientT:
        """进入同步上下文.

        Returns:
            ClientT: 当前客户端实例。
        """
        return self

    def __exit__(self, *args: object) -> None:
        """退出同步上下文并释放资源.

        Args:
            *args (object): 退出上下文时的异常类型、异常实例和回溯信息。
        """
        self.close()


def send_http(
    client, send: Callable[..., httpx.Response], *args, **kwargs
) -> httpx.Response:
    """发送 HTTP 请求并转换传输异常.

    Args:
        client: 绑定的客户端实例。
        send (Callable[..., httpx.Response]): 发送请求的函数。
        *args: 传递给目标函数的位置参数。
        **kwargs: 传递给目标函数的关键字参数。

    Returns:
        httpx.Response: 服务器返回的原始 HTTP 响应。
    """
    try:
        return send(*args, **kwargs)
    except (httpx.HTTPError, ValueError) as exc:
        error = _http_error(client, exc)
    # Raise outside the handler so credentials in the original exception stay private.
    raise error


async def _run_sync_io(call, *args, **kwargs):
    """在线程中执行阻塞的输入输出操作.

    Args:
        call: 需要执行的可调用对象。
        *args: 传递给目标函数的位置参数。
        **kwargs: 传递给目标函数的关键字参数。

    Returns:
        同步函数的返回值。
    """
    # A thread cannot be cancelled mid-read. Keep the caller's upload stream
    # and connection pool alive until the synchronous operation releases them.
    task = asyncio.create_task(asyncio.to_thread(call, *args, **kwargs))
    try:
        return await asyncio.shield(task)
    except asyncio.CancelledError:
        await asyncio.gather(task, return_exceptions=True)
        raise


async def _async_chunks(chunks):
    """异步读取同步数据流中的字节块.

    Args:
        chunks: 依次产生字节块的迭代对象。

    Yields:
        bytes: 从同步数据流读取的下一个字节块。
    """
    iterator = iter(chunks)
    end = object()
    while (chunk := await _run_sync_io(next, iterator, end)) is not end:
        yield chunk


async def async_send_http(client, send, *args, **kwargs):
    """异步发送 HTTP 请求并转换传输异常.

    Args:
        client: 绑定的客户端实例。
        send: 发送请求的函数。
        *args: 传递给目标函数的位置参数。
        **kwargs: 传递给目标函数的关键字参数。

    Returns:
        远端返回的 HTTP 响应。
    """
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
    """将传输错误转换为对应的微信客户端异常.

    Args:
        client: 绑定的客户端实例。
        exc: 原始异常。

    Returns:
        包含请求上下文的客户端异常。
    """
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
    """确定本次请求允许的重试次数.

    Args:
        client: 绑定的客户端实例。
        method: HTTP 请求方法。
        url: 请求地址。
        allow_retry: 是否允许重试。

    Returns:
        允许的重试次数。
    """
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
    """发送同步请求并按配置重试临时故障.

    Args:
        client: 绑定的客户端实例。
        method: HTTP 请求方法。
        url: 请求地址。
        handle_response: 处理 HTTP 响应的函数。
        allow_retry: 是否允许重试。
        **kwargs: 传递给目标函数的关键字参数。

    Returns:
        响应处理器的返回值。
    """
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
    """异步发送请求并按配置重试临时故障.

    Args:
        client: 绑定的客户端实例。
        method: HTTP 请求方法。
        url: 请求地址。
        handle_response: 处理 HTTP 响应的函数。
        allow_retry: 是否允许重试。
        **kwargs: 传递给目标函数的关键字参数。

    Returns:
        响应处理器的返回值。
    """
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
    """根据 HTTP 响应抛出客户端异常.

    Args:
        client: 绑定的客户端实例。
        status (int): HTTP 状态码。
    """
    error = client.network_error if status in GATEWAY_STATUSES else client.system_error
    raise error(f"WeChat request failed (HTTP {status})", status_code=status)


def check_unsigned_gateway(
    client, response: httpx.Response, header_prefix: str
) -> None:
    """检查缺少平台签名的网关错误响应.

    Args:
        client: 绑定的客户端实例。
        response (httpx.Response): 原始 HTTP 响应。
        header_prefix (str): 协议响应头的名称前缀。
    """
    # A gateway may return its own unsigned page. Trust only the HTTP status;
    # any reply carrying platform signature headers still requires verification.
    if response.status_code in GATEWAY_STATUSES and not any(
        name.startswith(header_prefix) for name in response.headers
    ):
        raise_http_error(client, response.status_code)


def raise_api_error(client, code, message, status: int) -> NoReturn:
    """根据微信错误码抛出业务异常或系统异常.

    Args:
        client: 绑定的客户端实例。
        code: 微信返回的错误码。
        message: 消息内容。
        status (int): HTTP 状态码。
    """
    if not isinstance(code, (int, str)) or isinstance(code, bool):
        raise client.system_error("Invalid WeChat error code", status_code=status)
    error = client.system_error if code in client.system_codes else client.api_error
    raise error(code=code, message=str(message), status_code=status)
