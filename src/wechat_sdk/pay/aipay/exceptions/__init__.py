"""Exceptions raised by the X402 client."""

from ...exceptions import (
    PayAPIError,
    PayError,
    PayNetworkError,
    PaySystemError,
    PayTransportError,
)


class X402Error(PayError):
    """Base class for X402 errors."""


class X402APIError(PayAPIError, X402Error):
    """The X402 API reported a business error."""


class X402TransportError(PayTransportError, X402Error):
    """The X402 request failed or returned an invalid response."""


class X402NetworkError(PayNetworkError, X402TransportError):
    """A retryable X402 network failure."""


class X402SystemError(PaySystemError, X402TransportError):
    """The X402 service failed or returned an unusable response."""
