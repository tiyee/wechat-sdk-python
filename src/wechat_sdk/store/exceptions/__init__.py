"""Exceptions raised by Store clients."""

from ...core.exceptions import (
    WeChatBusinessError,
    WeChatError,
    WeChatNetworkError,
    WeChatSystemError,
    WeChatTransportError,
)


class StoreError(WeChatError):
    """Base class for Store errors."""


class StoreAPIError(WeChatBusinessError, StoreError):
    """The Store API reported a business error."""


class StoreTransportError(WeChatTransportError, StoreError):
    """The Store request failed or returned an invalid response."""


class StoreNetworkError(WeChatNetworkError, StoreTransportError):
    """A retryable Store network failure."""


class StoreSystemError(WeChatSystemError, StoreTransportError):
    """The Store service failed or returned an unusable response."""
