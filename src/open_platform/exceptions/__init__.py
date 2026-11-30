"""Exceptions raised by OpenPlatform clients."""

from ...core.exceptions import (
    WeChatBusinessError,
    WeChatError,
    WeChatNetworkError,
    WeChatSystemError,
    WeChatTransportError,
)


class OpenPlatformError(WeChatError):
    """Base class for OpenPlatform errors."""


class OpenPlatformAPIError(WeChatBusinessError, OpenPlatformError):
    """The OpenPlatform API reported a business error."""


class OpenPlatformTransportError(WeChatTransportError, OpenPlatformError):
    """The OpenPlatform request failed or returned an invalid response."""


class OpenPlatformNetworkError(WeChatNetworkError, OpenPlatformTransportError):
    """A retryable OpenPlatform network failure."""


class OpenPlatformSystemError(WeChatSystemError, OpenPlatformTransportError):
    """The OpenPlatform service failed or returned an unusable response."""
