"""WeCom transport and per-identity credential caching.

Attributes:
    TOKEN_PARAMS: 各类凭据对应的协议参数名。
    TOKEN_ERRORS: 表示凭据失效的错误码集合。
"""

import hashlib
import json
from contextlib import contextmanager
from functools import partial
from threading import RLock
from time import time
from typing import TYPE_CHECKING, Any, Callable, cast, overload

import httpx
from pydantic import ValidationError

from .._refresh_lock import RefreshLock
from .._transport import (
    ClientSession,
    async_send_with_retries,
    raise_http_error,
    send_with_retries,
)
from ..core import MemoryTokenStore, TokenStore
from ..core.responses import ResultT
from .api import WorkAPI
from .exceptions import WorkAPIError, WorkNetworkError, WorkSystemError
from .models.media.media import MediaDownload
from .response_decoder import ResponseDecoder
from .result_processor import ResultProcessor

if TYPE_CHECKING:
    from .client import WorkClient

# Raw calls must also protect authorization codes, token grants and writes via GET.
_NO_REPLAY = frozenset(
    {
        "getuserinfo",
        "apply_mass_call_ticket",
        "delete",
        "gettoken",
        "upgrade_chatid_for_new_corp",
        "jscode2session",
        "delete_parent",
        "delete_student",
        "getuserinfo3rd",
        "del_contact_auth",
        "get_pre_auth_code",
        "contact_sync_success",
        "authsucc",
    }
)


def _can_retry(url: httpx.URL) -> bool:
    """检查企业微信 GET 请求是否允许重放.

    Args:
        url: 已校验的企业微信请求地址。

    Returns:
        bool: 操作不涉及一次性凭据或写入时为真。
    """
    return url.path.rstrip("/").rsplit("/", 1)[-1].lower() not in _NO_REPLAY


TOKEN_PARAMS = {
    "corp": "access_token",
    "suite": "suite_access_token",
    "provider": "provider_access_token",
    "bot": "access_token",
    "model": "model_access_token",
    "device": "device_access_token",
    "downstream": "access_token",
}


# Some error codes identify exactly which credential WeCom rejected.
TOKEN_ERRORS = {
    "suite": {40082, 42009},
    "model": {710400, 710401},
    "device": {40106, 42021},
}


class WorkSession(ClientSession):
    """管理企业微信不同身份的凭据缓存和请求会话.

    Attributes:
        role: 当前客户端的调用身份。
        default_credential: 底层请求默认使用的凭据类型。
        api_class: 请求使用的默认资源类。
        api_error: 微信返回业务错误时使用的异常类型。
        network_error: 网络传输失败时使用的异常类型。
        system_error: 系统错误对应的异常类型。
        system_codes: 按系统异常处理的微信错误码。
        response_decoder: 响应解码器。
        result_processor: 处理协议校验后的业务数据的对象。
    """

    role: str
    default_credential: str
    api_class = WorkAPI
    api_error = WorkAPIError
    network_error = WorkNetworkError
    system_error = WorkSystemError
    system_codes = (-1,)

    def __init__(self, *, token_store=None, **options):
        """为企业微信会话配置请求连接和凭据缓存.

        Args:
            token_store: 缓存访问凭据的存储后端。
            **options: 超时、同步 HTTP 客户端、凭据存储和重试配置。
        """
        super().__init__(
            token_store=token_store if token_store is not None else MemoryTokenStore(),
            **options,
        )
        self.response_decoder = ResponseDecoder()
        self.result_processor = ResultProcessor(self.system_error)
        self._token_lock = RLock()
        self._refresh_locks = {kind: RefreshLock() for kind in TOKEN_PARAMS}

    @property
    def _tokens(self) -> TokenStore:
        """获取客户端初始化时分配的凭据存储.

        Returns:
            TokenStore: 外部注入或默认的内存存储。
        """
        assert self.token_store is not None
        return self.token_store

    def _require_role(self, *roles):
        """校验当前客户端是否具有所需角色.

        Args:
            *roles: 允许访问的客户端角色。
        """
        if self.role not in roles:
            raise ValueError(f"This WeCom API requires a {' or '.join(roles)} client")

    def _token_source(self, kind: str) -> tuple[tuple[object, ...], Callable[..., Any]]:
        """拒绝当前身份不支持的凭据类型.

        Args:
            kind: 凭据类型。

        Returns:
            子类提供的缓存身份和取证方法。

        Raises:
            ValueError: 当前客户端无法提供该种凭据。
        """
        raise ValueError(f"{type(self).__name__} cannot supply a {kind} credential")

    def _lookup_token(self, kind):
        """查询指定身份的凭据缓存和刷新方式.

        Args:
            kind: 凭据类型。

        Returns:
            缓存键、可用记录和刷新函数组成的元组。
        """
        if self.role in ("self-built", "customized") and (
            kind == "corp"
            or (
                kind == "downstream"
                and not cast("WorkClient", self).app_id
                and not cast("WorkClient", self).secret_id
            )
        ):
            external = self._tokens.get("access_token")
            if external:
                return "access_token", (external, external), None
        identity, fetch = self._token_source(kind)
        digest = hashlib.sha256(json.dumps(identity).encode()).hexdigest()
        key = f"wecom:{self.role}:{kind}:{digest}"
        record = self._tokens.get(key)
        if record:
            cached = json.loads(record)
            if time() < cached["refresh_at"]:
                return key, (record, cached["token"]), None
        return key, None, fetch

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
                "Invalid WeCom credential response", client=self
            ) from None

    def _save_token(self, kind, key, result):
        """保存企业微信凭据及其过期信息.

        Args:
            kind: 凭据类型。
            key: 键名。
            result: 业务处理结果。

        Returns:
            缓存键、缓存记录及凭据字符串。
        """
        token = getattr(result, TOKEN_PARAMS[kind])
        ttl = result.expires_in
        record = json.dumps(
            {"token": token, "refresh_at": time() + ttl - min(60, ttl / 10)}
        )
        with self._token_lock:
            self._tokens.set(key, record)
        return key, record, token

    def _token_record(self, kind):
        """读取企业微信凭据，必要时刷新缓存.

        Args:
            kind: 凭据类型。

        Returns:
            缓存键、缓存记录及凭据字符串。
        """
        self._ensure_open()
        with self._refresh_locks[kind]:
            key, cached, fetch = self._lookup_token(kind)
            if cached is not None:
                return key, *cached
            assert fetch is not None
            with self._token_errors():
                return self._save_token(kind, key, fetch())

    async def _atoken_record(self, kind):
        """异步读取凭据，必要时刷新缓存.

        Args:
            kind: 凭据类型。

        Returns:
            缓存键、缓存记录及凭据字符串。
        """
        self._ensure_open()
        async with self._refresh_locks[kind]:
            key, cached, fetch = self._lookup_token(kind)
            if cached is not None:
                return key, *cached
            assert fetch is not None
            with self._token_errors():
                return self._save_token(kind, key, await fetch(asynchronous=True))

    def _discard_token(self, key, rejected):
        """仅在缓存值与失效凭据一致时删除记录.

        Args:
            key: 键名。
            rejected: 微信拒绝的凭据。
        """
        with self._token_lock:
            discard = getattr(self._tokens, "discard_if_equal", None)
            if discard is not None:
                discard(key, rejected)
            elif self._tokens.get(key) == rejected:
                self._tokens.set(key, "")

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
        method,
        path,
        *,
        api=None,
        inject_access_token=True,
        credential="default",
        token_param=None,
        unsupported=(),
        allow_retry=True,
        allow_binary=False,
        allow_csv=False,
        response_decoder=None,
        result_processor=None,
        **options,
    ):
        """向微信接口发送请求并处理响应.

        Args:
            method: HTTP 请求方法。
            path: 接口相对路径。
            api: 提供域名和路径校验的资源类。
            inject_access_token: 是否自动补充访问凭据。
            credential: 请求所用的凭据类型。
            token_param: 承载凭据的查询参数名。
            unsupported: 此接口明确不支持的应用身份。
            allow_retry: 是否允许重试。
            allow_binary: 是否接受二进制响应。
            allow_csv: 是否接受 CSV 账单或报表。
            response_decoder: 将 HTTP 响应解码为业务数据的函数。
            result_processor: 协议校验成功后调用的结果处理器。
            **options: 本次请求的查询参数、正文、请求头等选项。

        Returns:
            解码后的响应或结果处理器返回的对象。
        """
        url, kind, params, name = self._prepare_request(
            self._client,
            api,
            path,
            options,
            inject_access_token,
            credential,
            token_param,
            unsupported,
        )
        key = record = None
        if name is not None:
            key, record, token = self._token_record(kind)
            params = params.set(name, token)
        handle_response = self._response_handler(
            options,
            params,
            method,
            url,
            allow_binary,
            allow_csv,
            response_decoder,
            result_processor,
        )
        try:
            return send_with_retries(
                self,
                method,
                url,
                handle_response,
                allow_retry=allow_retry and _can_retry(url),
                **options,
            )
        except WorkAPIError as exc:
            if (
                key is not None
                and record
                and (
                    exc.code in (40001, 40014, 42001)
                    or exc.code in TOKEN_ERRORS.get(kind, ())
                )
            ):
                self._discard_token(key, record)
            raise

    async def _arequest(
        self,
        method,
        path,
        *,
        api=None,
        inject_access_token=True,
        credential="default",
        token_param=None,
        unsupported=(),
        allow_retry=True,
        allow_binary=False,
        allow_csv=False,
        response_decoder=None,
        result_processor=None,
        **options,
    ):
        """异步发送接口请求并处理响应.

        Args:
            method: HTTP 请求方法。
            path: 接口相对路径。
            api: 提供域名和路径校验的资源类。
            inject_access_token: 是否自动补充访问凭据。
            credential: 请求所用的凭据类型。
            token_param: 承载凭据的查询参数名。
            unsupported: 此接口明确不支持的应用身份。
            allow_retry: 是否允许重试。
            allow_binary: 是否接受二进制响应。
            allow_csv: 是否接受 CSV 账单或报表。
            response_decoder: 将 HTTP 响应解码为业务数据的函数。
            result_processor: 协议校验成功后调用的结果处理器。
            **options: 本次请求的查询参数、正文、请求头等选项。

        Returns:
            解码后的响应或结果处理器返回的对象。
        """
        url, kind, params, name = self._prepare_request(
            self._async_client,
            api,
            path,
            options,
            inject_access_token,
            credential,
            token_param,
            unsupported,
        )
        key = record = None
        if name is not None:
            key, record, token = await self._atoken_record(kind)
            params = params.set(name, token)
        handle_response = self._response_handler(
            options,
            params,
            method,
            url,
            allow_binary,
            allow_csv,
            response_decoder,
            result_processor,
        )
        try:
            return await async_send_with_retries(
                self,
                method,
                url,
                handle_response,
                allow_retry=allow_retry and _can_retry(url),
                **options,
            )
        except WorkAPIError as exc:
            if (
                key is not None
                and record
                and (
                    exc.code in (40001, 40014, 42001)
                    or exc.code in TOKEN_ERRORS.get(kind, ())
                )
            ):
                self._discard_token(key, record)
            raise

    def _prepare_request(
        self,
        http_client,
        api,
        path,
        options,
        inject_access_token,
        credential,
        token_param,
        unsupported,
    ):
        """准备请求地址及身份凭据参数.

        Args:
            http_client: 执行请求的 HTTP 客户端。
            api: 提供域名和路径校验的资源类。
            path: 接口相对路径。
            options: 传递给下层调用的选项。
            inject_access_token: 是否自动补充访问凭据。
            credential: 请求所用的凭据类型。
            token_param: 承载凭据的查询参数名。
            unsupported: 此接口明确不支持的应用身份。

        Returns:
            请求地址、凭据类型、查询参数和凭据参数名。
        """
        self._ensure_open()
        url = (api or self.api_class)._url(path)
        if options.pop("follow_redirects", False):
            raise ValueError("WeChat API requests cannot follow redirects")
        if self.role in unsupported:
            raise ValueError(f"{path} does not support {self.role} applications")
        token_name = None
        raw = credential == "default"
        kind = self.default_credential if raw else credential
        query = options.get("params")
        if not raw:
            # Resource signatures represent omitted optional query fields as None.
            query = {k: v for k, v in (query or {}).items() if v is not None}
            tokens = set(TOKEN_PARAMS.values())
            if tokens.intersection(http_client.params.keys()) or (
                kind
                and (
                    tokens.intersection(query) or tokens.intersection(url.params.keys())
                )
            ):
                raise ValueError(
                    "Configure WeCom credentials on the SDK client, not on the HTTP client"
                )
        params = url.params.merge(query or {})
        if inject_access_token and kind:
            name = token_param or TOKEN_PARAMS[kind]
            supplied = name in params or name in http_client.params
            if supplied and not raw:
                raise ValueError(f"Configure {name} on the WeCom client")
            # An unconfigured low-level WorkClient.request historically sends no token.
            anonymous = (
                raw
                and self.role == "self-built"
                and not cast("WorkClient", self).app_id
                and not self._tokens.get("access_token")
            )
            if not supplied and not anonymous:
                token_name = name
        return url, kind, params, token_name

    def _response_handler(
        self,
        options,
        params,
        method,
        url,
        allow_binary,
        allow_csv,
        response_decoder,
        result_processor,
    ):
        """绑定本次请求的响应处理选项.

        Args:
            options: 传递给下层调用的选项。
            params: URL 查询参数。
            method: HTTP 请求方法。
            url: 请求地址。
            allow_binary: 是否接受二进制响应。
            allow_csv: 是否接受 CSV 账单或报表。
            response_decoder: 将 HTTP 响应解码为业务数据的函数。
            result_processor: 协议校验成功后调用的结果处理器。

        Returns:
            绑定请求上下文的响应处理函数。
        """
        if params or "params" in options:
            options["params"] = params
        return partial(
            self._handle_result,
            method=method,
            url=url,
            allow_binary=allow_binary,
            allow_csv=allow_csv,
            response_decoder=response_decoder,
            result_processor=result_processor,
        )

    def _parse_response(self, response: httpx.Response, path, **options):
        """解码响应正文并检查协议错误.

        Args:
            response (httpx.Response): 原始 HTTP 响应。
            path: 接口相对路径。
            **options: 传递给下层调用的选项。

        Returns:
            协议校验通过后的业务数据。
        """
        data = self._decode_body(response, **options)
        if isinstance(data, dict):
            code = data.get("errcode")
            if code is not None and type(code) not in (str, int):
                raise self.system_error(
                    "Invalid WeCom error code", status_code=response.status_code
                )
            self._check_errcode(data, response.status_code)
        if not response.is_success:
            raise_http_error(self, response.status_code)
        if isinstance(data, dict) or (
            isinstance(data, (bytes, MediaDownload))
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
