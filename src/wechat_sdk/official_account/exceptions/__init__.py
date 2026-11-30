"""Exceptions raised by OfficialAccount clients."""

from ...core.exceptions import (
    WeChatBusinessError,
    WeChatError,
    WeChatNetworkError,
    WeChatSystemError,
    WeChatTransportError,
)


class OfficialAccountError(WeChatError):
    """Base class for OfficialAccount errors."""


class OfficialAccountAPIError(WeChatBusinessError, OfficialAccountError):
    """The OfficialAccount API reported a business error."""


class OfficialAccountTransportError(WeChatTransportError, OfficialAccountError):
    """The OfficialAccount request failed or returned an invalid response."""


class OfficialAccountNetworkError(WeChatNetworkError, OfficialAccountTransportError):
    """A retryable OfficialAccount network failure."""


class OfficialAccountSystemError(WeChatSystemError, OfficialAccountTransportError):
    """The OfficialAccount service failed or returned an unusable response."""
