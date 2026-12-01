"""Pluggable storage for access tokens and tickets."""

import json
from threading import Lock
from time import time
from typing import (
    TYPE_CHECKING,
    Callable,
    Dict,
    Optional,
    Protocol,
    runtime_checkable,
)

import httpx
from pydantic import ValidationError

from wechat_sdk.core.models import AccessTokenResponse

if TYPE_CHECKING:
    from .._transport import ClientSession


@runtime_checkable
class TokenStore(Protocol):
    """Credential stores implement get and set and control expiry and persistence."""

    def get(self, key: str) -> Optional[str]:
        """Return a stored value or None."""
        ...

    def set(self, key: str, value: str) -> None:
        """Save a value."""
        ...


class MemoryTokenStore:
    """Simple process-local store without automatic expiry."""

    def __init__(self) -> None:
        self._values: Dict[str, str] = {}
        self._lock = Lock()

    def get(self, key: str) -> Optional[str]:
        with self._lock:
            return self._values.get(key)

    def set(self, key: str, value: str) -> None:
        with self._lock:
            self._values[key] = value

    def discard_if_equal(self, key: str, value: str) -> None:
        """Remove the rejected credential only if it is still current."""
        with self._lock:
            if self._values.get(key) == value:
                del self._values[key]


def _cached_access_token(
    client: "ClientSession", fetch: Callable[[], AccessTokenResponse]
) -> str:
    store = client.token_store
    assert store is not None
    external = store.get("access_token")
    if external:
        return external

    # One record keeps the credential and its refresh time together
    # even when several clients share a persistent store.
    app_id = client._require_credential("app_id")
    key = f"stable_access_token:{app_id}"
    record = store.get(key)
    now = time()
    if record:
        cached = json.loads(record)
        if now < cached["refresh_at"]:
            return cached["access_token"]

    try:
        data = fetch()
    except ValidationError:
        raise client.system_error(
            "Invalid WeChat stable access token response", client=client
        ) from None
    token = data.access_token
    ttl = data.expires_in
    refresh_at = now + ttl - min(60, ttl / 10)
    store.set(key, json.dumps({"access_token": token, "refresh_at": refresh_at}))
    return token


def add_access_token(
    client: "ClientSession",
    url: httpx.URL,
    options: dict,
    fetch: Optional[Callable[[], str]] = None,
) -> Optional[str]:
    """Return the injected token, or None if the caller supplied the credential."""
    params = url.params.merge(options.get("params") or {})
    if "access_token" in params or "access_token" in client._client.params:
        if "access_token" in url.params and options.get("params"):
            options["params"] = params
        return None
    token = None
    if fetch is not None:
        token = fetch()
    elif client.token_store is not None:
        token = client.token_store.get("access_token")
    if token is not None:
        options["params"] = params.set("access_token", token)
    return token
