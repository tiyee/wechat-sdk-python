"""Exceptions raised by Work clients."""

from ...core.exceptions import (
    WeChatBusinessError,
    WeChatError,
    WeChatNetworkError,
    WeChatSystemError,
    WeChatTransportError,
)


class WorkError(WeChatError):
    """Base class for Work errors."""


class WorkAPIError(WeChatBusinessError, WorkError):
    """The Work API reported a business error."""


class WorkTransportError(WeChatTransportError, WorkError):
    """The Work request failed or returned an invalid response."""


class WorkNetworkError(WeChatNetworkError, WorkTransportError):
    """A retryable Work network failure."""


class WorkSystemError(WeChatSystemError, WorkTransportError):
    """The Work service failed or returned an unusable response."""
