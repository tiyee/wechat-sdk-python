"""Exceptions raised by MiniApp clients."""

from ...core.exceptions import (
    WeChatBusinessError,
    WeChatError,
    WeChatNetworkError,
    WeChatSystemError,
    WeChatTransportError,
)


class MiniAppError(WeChatError):
    """Base class for MiniApp errors."""


class MiniAppAPIError(WeChatBusinessError, MiniAppError):
    """The MiniApp API reported a business error."""


class MiniAppTransportError(WeChatTransportError, MiniAppError):
    """The MiniApp request failed or returned an invalid response."""


class MiniAppNetworkError(WeChatNetworkError, MiniAppTransportError):
    """A retryable MiniApp network failure."""


class MiniAppSystemError(WeChatSystemError, MiniAppTransportError):
    """The MiniApp service failed or returned an unusable response."""
