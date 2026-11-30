"""Exceptions raised by Pay clients."""

from ...core.exceptions import (
    WeChatBusinessError,
    WeChatError,
    WeChatNetworkError,
    WeChatSystemError,
    WeChatTransportError,
)


class PayError(WeChatError):
    """Base class for Pay errors."""


class PayAPIError(WeChatBusinessError, PayError):
    """The Pay API reported a business error."""

    def __init__(self, status_code: int, code: str, message: str, **context) -> None:
        super().__init__(code, message, status_code=status_code, **context)


class PayTransportError(WeChatTransportError, PayError):
    """The Pay request failed or returned an invalid response."""


class PayNetworkError(WeChatNetworkError, PayTransportError):
    """A retryable Pay network failure."""


class PaySystemError(WeChatSystemError, PayTransportError):
    """The Pay service failed or returned an unusable response."""


class PayCryptoError(PaySystemError, ValueError):
    """A payment key, signature, or ciphertext is invalid."""
