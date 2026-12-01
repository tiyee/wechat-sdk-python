"""HTTP session lifetime and failure handling shared by module clients."""

from typing import Callable, NoReturn, TypeVar

import httpx

from .core.client import BaseWeChatClient
from .core.exceptions import (
    ClientException,
    WeChatNetworkError,
    WeChatSystemError,
    _original_request,
)

ClientT = TypeVar("ClientT", bound="ClientSession")
GATEWAY_STATUSES = (502, 503, 504)


class ClientSession(BaseWeChatClient):
    """Manage the module client's connection pool and response context."""

    system_error: type[WeChatSystemError]

    def __init__(self, **options):
        super().__init__(**options)
        self._owns_client = self.http_client is None
        self._client = (
            self.http_client
            if self.http_client is not None
            else httpx.Client(timeout=self.timeout)
        )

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
                self.result_processor.check_file_error(
                    data, res.status_code, **token_options
                )
            processor = (
                self.result_processor.identity
                if result_processor is None
                else result_processor
            )
            return processor(data)
        except ClientException as exc:
            if exc.client is None:
                exc._set_context(self, None, res)
            raise

    def close(self) -> None:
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
    except (
        httpx.NetworkError,
        httpx.TimeoutException,
        httpx.RemoteProtocolError,
        httpx.ProxyError,
    ) as exc:
        error = client.network_error(
            f"WeChat request failed ({type(exc).__name__})",
            client=client,
            request=_original_request(exc),
        )
    except (httpx.HTTPError, ValueError) as exc:
        error = client.system_error(
            f"WeChat request failed ({type(exc).__name__})",
            client=client,
            request=_original_request(exc)
            if isinstance(exc, httpx.HTTPError)
            else None,
            response=exc.response if isinstance(exc, httpx.HTTPStatusError) else None,
        )
    # The original HTTPX error can contain credentials in its request URL.
    raise error


def send_with_retries(client, method, url, handle_response, *, allow_retry, **kwargs):
    """Retry safe HTTP exchanges when sending or handling a gateway response fails."""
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
