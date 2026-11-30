"""Exceptions raised by Channels clients."""

from ...core.exceptions import (
    WeChatBusinessError,
    WeChatError,
    WeChatNetworkError,
    WeChatSystemError,
    WeChatTransportError,
)


class ChannelsError(WeChatError):
    """Base class for Channels errors."""


class ChannelsAPIError(WeChatBusinessError, ChannelsError):
    """The Channels API reported a business error."""


class ChannelsTransportError(WeChatTransportError, ChannelsError):
    """The Channels request failed or returned an invalid response."""


class ChannelsNetworkError(WeChatNetworkError, ChannelsTransportError):
    """A retryable Channels network failure."""


class ChannelsSystemError(WeChatSystemError, ChannelsTransportError):
    """The Channels service failed or returned an unusable response."""
