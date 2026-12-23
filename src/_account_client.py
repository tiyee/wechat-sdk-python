"""HTTP session for accounts that obtain their own global access token."""

import json
from abc import abstractmethod
from contextlib import contextmanager
from functools import partial
from threading import Lock
from typing import Any, Callable, Optional, overload
from weakref import WeakValueDictionary

from pydantic import ValidationError

from ._refresh_lock import RefreshLock
from ._transport import (
    ClientSession,
    async_send_with_retries,
    raise_http_error,
    send_with_retries,
)
from .core import session
from .core.exceptions import WeChatBusinessError
from .core.responses import ResultT
from .core.session import (
    _cached_access_token,
    _store_access_token,
    _token_params,
    add_access_token,
)


class _AccountLock(RefreshLock):
    """协调账号凭据的刷新和缓存更新.

    Attributes:
        store_lock: 保护凭据存储的锁。
        generation: 当前缓存的更新代数。
    """

    def __init__(self):
        """为账号凭据初始化刷新锁和缓存访问锁."""
        super().__init__()
        self.store_lock = Lock()
        self.generation = 0


_account_locks = WeakValueDictionary()
_account_locks_guard = Lock()


class AccountTokenSession(ClientSession):
    """管理账号访问凭据及微信接口请求."""

    def __init__(self, **options):
        """初始化账号会话并绑定凭据存储.

        Args:
            **options: 超时、同步 HTTP 客户端、凭据存储和重试配置。
        """
        super().__init__(**options)
        # Clients for one account and store serialize refresh and invalidation.
        # Release the registry entry when the last such client is collected.
        identity = (id(self.token_store), self.app_id)
        with _account_locks_guard:
            lock = _account_locks.get(identity)
            if lock is None:
                lock = _account_locks[identity] = _AccountLock()
            self._token_lock = lock

    @abstractmethod
    def _fetch_access_token(self, *, asynchronous=False):
        """缓存未命中时，向微信获取当前产品的稳定访问凭据.

        Args:
            asynchronous: 是否使用异步请求。

        Returns:
            微信返回的凭据响应，异步调用时为对应的可等待对象。
        """

    def get_access_token(self) -> str:
        """接口英文名：getStableAccessToken.

        该接口用于获取当前账号可用的全局 access_token，并按有效期复用凭据。

        Returns:
            str: 当前账号的 access_token 字符串。缓存失效时客户端会重新获取。
        """
        with self._token_lock:
            cached = _cached_access_token(self)
            if cached is not None:
                return cached
            generation = self._token_lock.generation
            now = session.time()
            with self._token_errors():
                data = self._fetch_access_token()
            with self._token_lock.store_lock:
                if self._token_lock.generation == generation:
                    _store_access_token(self, data, now)
            return data.access_token

    async def aget_access_token(self) -> str:
        """接口英文名：getStableAccessToken.

        该接口用于获取当前账号可用的全局 access_token，并按有效期复用凭据。

        Returns:
            str: 当前账号的 access_token 字符串。缓存失效时客户端会重新获取。
        """
        async with self._token_lock:
            cached = _cached_access_token(self)
            if cached is not None:
                return cached
            generation = self._token_lock.generation
            now = session.time()
            with self._token_errors():
                data = await self._fetch_access_token(asynchronous=True)
            with self._token_lock.store_lock:
                if self._token_lock.generation == generation:
                    _store_access_token(self, data, now)
            return data.access_token

    @contextmanager
    def _token_errors(self):
        """将凭据响应校验错误转换为微信系统异常.

        Yields:
            None: 允许在上下文内请求并解析凭据。
        """
        try:
            yield
        except ValidationError:
            raise self.system_error(
                "Invalid WeChat stable access token response", client=self
            ) from None

    def invalidate_access_token(self) -> None:
        """立即作废当前账号缓存的全局 access_token，下次请求时重新获取."""
        self._invalidate_cached_token(None)

    def _invalidate_cached_token(self, rejected: Optional[str]) -> None:
        """清除已失效且尚未被替换的访问凭据.

        Args:
            rejected (Optional[str]): 微信拒绝的凭据。
        """
        store = self.token_store
        with self._token_lock.store_lock:
            if rejected is None:
                self._token_lock.generation += 1
            external = store.get("access_token")
            if external and (rejected is None or external == rejected):
                self._discard_token("access_token", external)
            if self.app_id:
                key = f"stable_access_token:{self.app_id}"
                record = store.get(key)
                if record and (
                    rejected is None or json.loads(record)["access_token"] == rejected
                ):
                    self._discard_token(key, record)

    def _discard_token(self, key: str, value: str) -> None:
        """仅在缓存值与失效凭据一致时删除记录.

        Args:
            key (str): 键名。
            value (str): 待处理的值。
        """
        store = self.token_store
        discard = getattr(store, "discard_if_equal", None)
        if discard is not None:
            discard(key, value)
        elif store.get(key) == value:
            store.set(key, "")

    @overload
    def request(
        self,
        method: str,
        path: str,
        *,
        result_processor: Callable[[Any], ResultT],
        **options: Any,
    ) -> ResultT: ...
    @overload
    def request(
        self, method: str, path: str, *, result_processor: None = None, **options: Any
    ) -> Any: ...

    def request(
        self,
        method: str,
        path: str,
        *,
        api=None,
        inject_access_token=True,
        allow_retry=True,
        allow_binary=False,
        allow_csv=False,
        response_decoder=None,
        result_processor=None,
        **options,
    ):
        """向微信接口发送请求并处理响应.

        Args:
            method (str): HTTP 请求方法。
            path (str): 接口相对路径。
            api: 提供域名和路径校验的资源类。
            inject_access_token: 是否自动补充访问凭据。
            allow_retry: 是否允许重试。
            allow_binary: 是否接受二进制响应。
            allow_csv: 是否接受 CSV 账单或报表。
            response_decoder: 将 HTTP 响应解码为业务数据的函数。
            result_processor: 协议校验成功后调用的结果处理器。
            **options: 本次请求的查询参数、正文、请求头等选项。

        Returns:
            解码后的响应或结果处理器返回的对象。
        """
        url = self._request_url(self._client, api, path, options)
        managed_token = add_access_token(
            self, url, options, self.get_access_token, inject=inject_access_token
        )
        handle_response = partial(
            self._handle_result,
            managed_token=managed_token,
            method=method,
            url=url,
            result_processor=result_processor,
            allow_binary=allow_binary,
            allow_csv=allow_csv,
            response_decoder=response_decoder,
        )
        return send_with_retries(
            self, method, url, handle_response, allow_retry=allow_retry, **options
        )

    async def _arequest(
        self,
        method: str,
        path: str,
        *,
        api=None,
        inject_access_token=True,
        allow_retry=True,
        allow_binary=False,
        allow_csv=False,
        response_decoder=None,
        result_processor=None,
        **options,
    ):
        """异步发送接口请求并处理响应.

        Args:
            method (str): HTTP 请求方法。
            path (str): 接口相对路径。
            api: 提供域名和路径校验的资源类。
            inject_access_token: 是否自动补充访问凭据。
            allow_retry: 是否允许重试。
            allow_binary: 是否接受二进制响应。
            allow_csv: 是否接受 CSV 账单或报表。
            response_decoder: 将 HTTP 响应解码为业务数据的函数。
            result_processor: 协议校验成功后调用的结果处理器。
            **options: 本次请求的查询参数、正文、请求头等选项。

        Returns:
            解码后的响应或结果处理器返回的对象。
        """
        http_client = self._async_client
        url = self._request_url(http_client, api, path, options)
        params = _token_params(url, options, http_client, inject_access_token)
        managed_token = await self.aget_access_token() if params is not None else None
        if params is not None:
            options["params"] = params.set("access_token", managed_token)
        handle_response = partial(
            self._handle_result,
            managed_token=managed_token,
            method=method,
            url=url,
            result_processor=result_processor,
            allow_binary=allow_binary,
            allow_csv=allow_csv,
            response_decoder=response_decoder,
        )
        return await async_send_with_retries(
            self, method, url, handle_response, allow_retry=allow_retry, **options
        )

    def _request_url(self, http_client, api, path, options):
        """解析接口域名和相对路径，构造请求地址.

        Args:
            http_client: 执行请求的 HTTP 客户端。
            api: 提供域名和路径校验的资源类。
            path: 接口相对路径。
            options: 传递给下层调用的选项。

        Returns:
            完整的 HTTP 请求地址。
        """
        url = (api or self.api_class)._url(path)
        if options.pop("follow_redirects", False):
            raise ValueError("WeChat API requests cannot follow redirects")
        if api is not None and "access_token" in http_client.params:
            raise ValueError("Configure access_token on the SDK client or token store")
        return url

    def _check_errcode(self, data, status, *, managed_token=None):
        """检查微信业务错误码并在失败时抛出异常.

        Args:
            data: 待处理的数据。
            status: HTTP 状态码。
            managed_token: 当前请求由客户端注入的凭据。
        """
        try:
            super()._check_errcode(data, status)
        except WeChatBusinessError as exc:
            if managed_token is not None and exc.code in (40001, 40014, 42001):
                self._invalidate_cached_token(managed_token)
            raise

    def _check_response_error(self, path, data, status, *, managed_token=None):
        """检查当前接口的业务错误并处理失效凭据.

        Args:
            path: 接口相对路径。
            data: 待处理的数据。
            status: HTTP 状态码。
            managed_token: 当前请求由客户端注入的凭据。
        """
        self._check_errcode(data, status, managed_token=managed_token)

    def _parse_response(self, response, path, *, managed_token=None, **options):
        """解码响应正文并检查协议错误.

        Args:
            response: 原始 HTTP 响应。
            path: 接口相对路径。
            managed_token: 当前请求由客户端注入的凭据。
            **options: 传递给下层调用的选项。

        Returns:
            协议校验通过后的业务数据。
        """
        data = self._decode_body(response, **options)
        if isinstance(data, dict):
            self._check_response_error(
                path, data, response.status_code, managed_token=managed_token
            )
        if not response.is_success:
            raise_http_error(self, response.status_code)
        if isinstance(data, dict) or (
            isinstance(data, bytes)
            and (
                options.get("allow_binary")
                or options.get("allow_csv")
                or options.get("response_decoder") is not None
            )
        ):
            return data
        raise self.system_error(
            "WeChat response must be a JSON object", status_code=response.status_code
        )
