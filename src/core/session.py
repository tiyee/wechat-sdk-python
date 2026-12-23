"""Pluggable storage for access tokens and tickets."""

import heapq
import json
from math import isfinite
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

from .models import AccessTokenResponse

if TYPE_CHECKING:
    from .._transport import ClientSession


@runtime_checkable
class TokenStore(Protocol):
    """Credential stores implement get and set and control expiry and persistence."""

    def get(self, key: str) -> Optional[str]:
        """Return a stored value or None.

        Args:
            key (str): 键名。

        Returns:
            Optional[str]: 有效的凭据字符串，未找到时为 None。
        """
        ...

    def set(self, key: str, value: str) -> None:
        """Save a value.

        Args:
            key (str): 键名。
            value (str): 存储的凭据字符串。
        """
        ...


class MemoryTokenStore:
    """Thread-safe process-local storage with optional per-key expiration."""

    def __init__(self) -> None:
        """创建空的进程内凭据缓存和过期队列."""
        self._values: Dict[str, str] = {}
        self._deadlines: dict[str, float] = {}
        self._expirations: list[tuple[float, str]] = []
        self._lock = Lock()

    def _expire(self) -> None:
        """清理已经过期的凭据."""
        if not self._expirations:
            return
        now = time()
        while self._expirations and self._expirations[0][0] <= now:
            deadline, key = heapq.heappop(self._expirations)
            if self._deadlines.get(key) == deadline:
                del self._values[key], self._deadlines[key]

    def get(self, key: str) -> Optional[str]:
        """读取指定键对应的有效凭据.

        Args:
            key (str): 键名。

        Returns:
            Optional[str]: 有效的凭据字符串，未找到时为 None。
        """
        with self._lock:
            self._expire()
            return self._values.get(key)

    def set(self, key: str, value: str) -> None:
        """保存凭据并移除原有过期限制.

        Args:
            key (str): 键名。
            value (str): 存储的凭据字符串。
        """
        with self._lock:
            self._expire()
            self._deadlines.pop(key, None)
            self._values[key] = value

    def set_with_expiry(self, key: str, value: str, expires_at: float) -> None:
        """Store a value until the given Unix timestamp.

        Args:
            key (str): 键名。
            value (str): 存储的凭据字符串。
            expires_at (float): 过期时刻的 Unix 时间戳。
        """
        if not isfinite(expires_at):
            raise ValueError("expires_at must be a finite Unix timestamp")
        with self._lock:
            self._values[key] = value
            self._deadlines[key] = expires_at
            heapq.heappush(self._expirations, (expires_at, key))
            self._expire()

    def discard_if_equal(self, key: str, value: str) -> None:
        """Remove the rejected credential only if it is still current.

        Args:
            key (str): 键名。
            value (str): 存储的凭据字符串。
        """
        with self._lock:
            if self._values.get(key) == value:
                del self._values[key]
                self._deadlines.pop(key, None)


def _cached_access_token(client: "ClientSession") -> Optional[str]:
    """读取仍在有效期内的账号访问凭据.

    Args:
        client ('ClientSession'): 绑定的客户端实例。

    Returns:
        Optional[str]: 有效的缓存凭据，缓存未命中时为 None。
    """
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

    return None


def _store_access_token(client, data: AccessTokenResponse, now: float) -> None:
    """保存账号访问凭据和过期信息.

    Args:
        client: 绑定的客户端实例。
        data (AccessTokenResponse): 待处理的数据。
        now (float): 当前 Unix 时间戳。
    """
    key = f"stable_access_token:{client.app_id}"
    token = data.access_token
    ttl = data.expires_in
    refresh_at = now + ttl - min(60, ttl / 10)
    client.token_store.set(
        key, json.dumps({"access_token": token, "refresh_at": refresh_at})
    )


def _token_params(url: httpx.URL, options: dict, http_client, inject: bool):
    """Merge parameters and return them only when an SDK token should be injected.

    Args:
        url (httpx.URL): 请求地址。
        options (dict): 传递给下层调用的选项。
        http_client: 执行请求的 HTTP 客户端。
        inject (bool): 是否自动注入访问凭据。

    Returns:
        需注入凭据的查询参数，无需注入时为 None。
    """
    params = url.params.merge(options.get("params") or {})
    if url.query:
        options["params"] = params
    if (
        inject
        and "access_token" not in params
        and "access_token" not in http_client.params
    ):
        return params
    return None


def add_access_token(
    client: "ClientSession",
    url: httpx.URL,
    options: dict,
    fetch: Optional[Callable[[], str]] = None,
    *,
    inject: bool = True,
) -> Optional[str]:
    """Merge path and call parameters, returning the SDK-injected token if any.

    Args:
        client ('ClientSession'): 绑定的客户端实例。
        url (httpx.URL): 请求地址。
        options (dict): 传递给下层调用的选项。
        fetch (Optional[Callable[[], str]]): 获取新凭据的函数。
        inject (bool): 是否自动注入访问凭据。

    Returns:
        Optional[str]: 注入的访问凭据，未注入时为 None。
    """
    params = _token_params(url, options, client._client, inject)
    if params is None:
        return None
    token = None
    if fetch is not None:
        token = fetch()
    elif client.token_store is not None:
        token = client.token_store.get("access_token")
    if token is not None:
        options["params"] = params.set("access_token", token)
    return token
