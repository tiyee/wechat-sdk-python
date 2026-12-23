"""Exceptions raised by the SDK."""

from typing import TYPE_CHECKING, Optional, Union

import httpx

from ..request import renamed_keywords

if TYPE_CHECKING:
    from ..client import BaseWeChatClient


def _original_request(
    source: Union[httpx.Response, httpx.HTTPError],
) -> Optional[httpx.Request]:
    """获取导致异常的原始请求.

    Args:
        source (Union[httpx.Response, httpx.HTTPError]): 输入数据来源。

    Returns:
        Optional[httpx.Request]: 原始请求，缺少上下文时为 None。
    """
    try:
        return source.request
    except RuntimeError:
        # HTTPX also supports constructing a response or error without a request.
        return None


class ClientException(Exception):
    """A client failure with the original HTTP exchange when available.

    Attributes:
        retryable: 是否可在短暂等待后重试。
        code: 错误码。
        message: 错误信息。
        client: 触发异常的客户端。
        request: 原始 HTTP 请求，未取得时为 None。
        response: 原始 HTTP 响应，未取得时为 None。
        status_code: HTTP 状态码。
        err_code: 微信返回的错误码。
        err_msg: 微信返回的错误消息。
        errcode: 微信返回的错误码。
        errmsg: 微信返回的错误信息。
    """

    retryable = False

    @renamed_keywords(errcode="err_code", errmsg="err_msg")
    def __init__(
        self,
        err_code: Optional[Union[int, str]],
        err_msg: str,
        *,
        client: Optional["BaseWeChatClient"] = None,
        request: Optional[httpx.Request] = None,
        response: Optional[httpx.Response] = None,
        status_code: Optional[int] = None,
    ) -> None:
        """记录错误码、错误信息和关联的 HTTP 请求.

        Args:
            err_code (Optional[Union[int, str]]): 微信错误码。
            err_msg (str): 错误说明。
            client (Optional['BaseWeChatClient']): 绑定的客户端实例。
            request (Optional[httpx.Request]): 本次 HTTP 请求。
            response (Optional[httpx.Response]): 原始 HTTP 响应。
            status_code (Optional[int]): HTTP 状态码。
        """
        self.code = err_code
        self.message = err_msg
        self.status_code = status_code
        self._set_context(client, request, response)
        description = (
            err_msg if err_code is None else f"WeChat API error {err_code}: {err_msg}"
        )
        super().__init__(description)

    @property
    def err_code(self) -> Optional[Union[int, str]]:
        """读取微信错误码.

        Returns:
            Optional[Union[int, str]]: 微信返回的错误码。
        """
        return self.code

    @property
    def err_msg(self) -> str:
        """读取微信错误信息.

        Returns:
            str: 错误原因。
        """
        return self.message

    errcode = err_code
    errmsg = err_msg

    def _set_context(
        self,
        client: Optional["BaseWeChatClient"],
        request: Optional[httpx.Request],
        response: Optional[httpx.Response],
    ) -> None:
        """记录触发异常的请求和响应.

        Args:
            client (Optional['BaseWeChatClient']): 绑定的客户端实例。
            request (Optional[httpx.Request]): 本次 HTTP 请求。
            response (Optional[httpx.Response]): 原始 HTTP 响应。
        """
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
        """保存 SDK 错误及调用上下文.

        Args:
            message (str): 错误说明。
            code: 微信返回的错误码。
            **context: 本次调用的上下文。
        """
        super().__init__(code, message, **context)


class WeChatTransportError(WeChatError):
    """Compatibility base for network and invalid-response errors."""


class WeChatNetworkError(WeChatTransportError):
    """A transient connection, timeout or gateway failure.

    Attributes:
        retryable: 是否可在短暂等待后重试。
    """

    retryable = True


class WeChatAPIError(WeChatError):
    """WeChat returned a nonzero error code."""

    def __init__(
        self,
        code: Optional[Union[int, str]],
        message: str,
        **context,
    ) -> None:
        """记录微信返回的错误及请求上下文.

        Args:
            code (Optional[Union[int, str]]): 微信返回的错误码。
            message (str): 错误说明。
            **context: 本次调用的上下文。
        """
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
        """记录系统错误和关联的 HTTP 响应.

        Args:
            message (str): 错误说明。
            code (Optional[Union[int, str]]): 微信返回的错误码。
            **context: 本次调用的上下文。
        """
        super().__init__(code, message, **context)
