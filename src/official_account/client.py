"""Client for WeChat official account APIs."""

from time import time
from typing import Optional

import httpx

from .._account_client import AccountTokenSession
from ..core import MemoryTokenStore, TokenStore
from ..core._callback import DEFAULT_CALLBACK_MAX_SKEW_SECONDS
from ..core.crypto import _APIEncryptionMixin
from .base_api import OfficialAccountAPI
from .callback import Callback, CallbackMode
from .exceptions import (
    OfficialAccountAPIError,
    OfficialAccountNetworkError,
    OfficialAccountSystemError,
)
from .response_decoder import ResponseDecoder
from .result_processor import ResultProcessor


class OfficialAccountClient(_APIEncryptionMixin, AccountTokenSession):
    """微信公众号客户端，各接口共用连接池和凭据存储.

    Attributes:
        token_store: 凭据存储后端。
        response_decoder: 响应解码器。
        api_class: 请求使用的默认资源类。
        system_codes: 按系统异常处理的微信错误码。
        api_error: 微信返回业务错误时使用的异常类型。
        network_error: 网络传输失败时使用的异常类型。
        system_error: 系统错误对应的异常类型。
        app_id: 应用 AppID。
        secret_id: 当前账号的应用密钥。
        mch_id: 商户号。
        callback: 微信推送回调处理器。
        result_processor: 处理协议校验后的业务数据的对象。
    """

    token_store: TokenStore
    response_decoder: ResponseDecoder
    api_class = OfficialAccountAPI
    system_codes = (-1,)
    api_error = OfficialAccountAPIError
    network_error = OfficialAccountNetworkError
    system_error = OfficialAccountSystemError

    def __init__(
        self,
        *,
        app_id: Optional[str] = None,
        secret_id: Optional[str] = None,
        mch_id: Optional[str] = None,
        timeout: float = 10.0,
        http_client: Optional[httpx.Client] = None,
        async_http_client: Optional[httpx.AsyncClient] = None,
        token_store: Optional[TokenStore] = None,
        max_retries: int = 0,
        callback_token: Optional[str] = None,
        callback_max_skew_seconds: int = DEFAULT_CALLBACK_MAX_SKEW_SECONDS,
        encoding_aes_key: Optional[str] = None,
        callback_mode: Optional[CallbackMode] = None,
    ) -> None:
        """配置 OfficialAccountClient 的调用凭据和 HTTP 连接.

        Args:
            app_id (Optional[str]): 当前应用的 AppID。
            secret_id (Optional[str]): 当前账号的应用密钥。
            mch_id (Optional[str]): 商户号。
            timeout (float): HTTP 请求超时配置。
            http_client (Optional[httpx.Client]): 执行请求的 HTTP 客户端。
            async_http_client (Optional[httpx.AsyncClient]): 供异步请求复用的 HTTP 客户端。
            token_store (Optional[TokenStore]): 缓存访问凭据的存储后端。
            max_retries (int): 最大重试次数。
            callback_token (Optional[str]): 微信回调配置中的 Token。
            callback_max_skew_seconds (int): 回调时间戳允许的最大偏差秒数。
            encoding_aes_key (Optional[str]): 微信后台配置的 EncodingAESKey。
            callback_mode (Optional[CallbackMode]): 消息回调的加密模式。
        """
        self.app_id = app_id
        self.secret_id = secret_id
        self.mch_id = mch_id
        if callback_token is None and (
            encoding_aes_key is not None or callback_mode is not None
        ):
            raise ValueError("Configure callback_token to enable callbacks")
        self.callback = (
            Callback(
                callback_token,
                app_id=self.app_id,
                encoding_aes_key=encoding_aes_key,
                callback_max_skew_seconds=callback_max_skew_seconds,
                mode=callback_mode,
            )
            if callback_token is not None
            else None
        )
        super().__init__(
            timeout=timeout,
            http_client=http_client,
            async_http_client=async_http_client,
            token_store=token_store if token_store is not None else MemoryTokenStore(),
            max_retries=max_retries,
        )
        self.response_decoder = ResponseDecoder()
        self.result_processor = ResultProcessor(self.system_error)

    def _fetch_access_token(self, *, asynchronous=False):
        """向微信获取新的稳定访问凭据.

        Args:
            asynchronous: 是否使用异步请求。

        Returns:
            微信返回的凭据响应，异步调用时为对应的可等待对象。
        """
        if asynchronous:
            from .aio_api.base import BaseAPI
        else:
            from .api.base import BaseAPI

        return BaseAPI(self).get_stable_access_token(force_refresh=False)

    def _oauth_token_key(self, open_id: str) -> str:
        """构造用户网页授权凭据的缓存键.

        Args:
            open_id (str): 用户在当前应用的 OpenID。

        Returns:
            str: 按用户区分的凭据键名。
        """
        app_id = self._require_credential("app_id")
        return f"oauth_access_token:{app_id}:{open_id}"

    def _store_oauth_token(
        self, open_id: str, token: str, expires_in: int = 7200
    ) -> None:
        """缓存用户的网页授权凭据.

        Args:
            open_id (str): 用户在当前应用的 OpenID。
            token (str): 访问凭据。
            expires_in (int): 凭据有效期，单位为秒。
        """
        if not open_id or not token:
            return
        key = self._oauth_token_key(open_id)
        expires_at = time() + expires_in
        record = f"oauth-v1:{expires_at}:{token}"
        store_with_expiry = getattr(self.token_store, "set_with_expiry", None)
        if store_with_expiry is not None:
            store_with_expiry(key, record, expires_at)
        else:
            self.token_store.set(key, record)

    def _oauth_token(self, open_id: str) -> str:
        """读取指定用户的网页授权凭据.

        Args:
            open_id (str): 用户在当前应用的 OpenID。

        Returns:
            str: 用于网页授权请求的凭据。
        """
        key = self._oauth_token_key(open_id)
        record = self.token_store.get(key)
        if record:
            if not record.startswith("oauth-v1:"):
                # 旧版及外部存储写入的原始凭据由其提供方管理有效期。
                return record
            _, expires_at, token = record.split(":", 2)
            if time() < float(expires_at):
                return token
            # 过期时间已经使旧记录失效。只有存储支持原子比较删除时才清理，
            # 避免较早的读取覆盖其他实例刚刷新的用户凭据。
            discard = getattr(self.token_store, "discard_if_equal", None)
            if discard is not None:
                discard(key, record)
        raise ValueError("Obtain or refresh a web OAuth access token for this OpenID")
