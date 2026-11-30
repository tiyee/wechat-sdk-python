"""Exceptions raised by the PayV2 client."""

from ...exceptions import (
    PayAPIError,
    PayCryptoError,
    PayError,
    PayNetworkError,
    PaySystemError,
    PayTransportError,
)


class PayV2Error(PayError):
    """Base class for PayV2 errors."""


class PayV2APIError(PayAPIError, PayV2Error):
    """The PayV2 API reported a business error."""


class PayV2TransportError(PayTransportError, PayV2Error):
    """The PayV2 request failed or returned an invalid response."""


class PayV2NetworkError(PayNetworkError, PayV2TransportError):
    """A retryable PayV2 network failure."""


class PayV2SystemError(PaySystemError, PayV2TransportError):
    """The PayV2 service failed or returned an unusable response."""


class PayV2CryptoError(PayCryptoError, PayV2SystemError):
    """The V2 response or notification failed verification."""
