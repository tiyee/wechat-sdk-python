"""Exceptions raised by the SDK."""

from typing import TYPE_CHECKING, Optional, Union

import httpx

if TYPE_CHECKING:
    from ..client import BaseWeChatClient


def _original_request(
    source: Union[httpx.Response, httpx.HTTPError],
) -> Optional[httpx.Request]:
    try:
        return source.request
    except RuntimeError:
        # HTTPX also supports constructing a response or error without a request.
        return None


class ClientException(Exception):
    """A client failure with the original HTTP exchange when available."""

    retryable = False

    def __init__(
        self,
        errcode: Optional[Union[int, str]],
        errmsg: str,
        *,
        client: Optional["BaseWeChatClient"] = None,
        request: Optional[httpx.Request] = None,
        response: Optional[httpx.Response] = None,
        status_code: Optional[int] = None,
    ) -> None:
        self.code = errcode
        self.message = errmsg
        self.status_code = status_code
        self._set_context(client, request, response)
        description = (
            errmsg if errcode is None else f"WeChat API error {errcode}: {errmsg}"
        )
        super().__init__(description)

    @property
    def errcode(self) -> Optional[Union[int, str]]:
        return self.code

    @property
    def errmsg(self) -> str:
        return self.message

    def _set_context(
        self,
        client: Optional["BaseWeChatClient"],
        request: Optional[httpx.Request],
        response: Optional[httpx.Response],
    ) -> None:
        self.client = client
        self.response = response
        self.request = request
        if response is not None:
            self.status_code = response.status_code
            if request is None:
                self.request = _original_request(response)


class WeChatError(ClientException):
    """Base class for SDK errors."""

    def __init__(self, message: str, *, code=None, **context) -> None:
        super().__init__(code, message, **context)


class WeChatTransportError(WeChatError):
    """Compatibility base for network and invalid-response errors."""


class WeChatNetworkError(WeChatTransportError):
    """A transient connection, timeout or gateway failure."""

    retryable = True


class WeChatAPIError(WeChatError):
    """WeChat returned a nonzero error code."""

    def __init__(
        self,
        code: Optional[Union[int, str]],
        message: str,
        **context,
    ) -> None:
        super().__init__(message, code=code, **context)


class WeChatBusinessError(WeChatAPIError):
    """WeChat rejected the operation with a business error code."""


class WeChatSystemError(WeChatAPIError, WeChatTransportError):
    """A platform system error or an unusable response."""

    def __init__(
        self,
        message: str,
        *,
        code: Optional[Union[int, str]] = None,
        **context,
    ) -> None:
        super().__init__(code, message, **context)
