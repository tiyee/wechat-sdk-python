"""Client for a single WeChat Store account."""

from typing import Optional

import httpx

from .._account_client import AccountTokenSession
from ..core import MemoryTokenStore, TokenStore
from ..core.crypto import EncryptionConfig, _APIEncryptionMixin
from .api._api import StoreAPI
from .exceptions import StoreAPIError, StoreNetworkError, StoreSystemError
from .response_decoder import ResponseDecoder
from .result_processor import ResultProcessor


class StoreClient(_APIEncryptionMixin, AccountTokenSession):
    """Credentials and HTTP transport for a WeChat Store account.

    Attributes:
        response_decoder: 响应解码器。
        api_class: 请求使用的默认资源类。
        system_codes: 按系统异常处理的微信错误码。
        api_error: 微信返回业务错误时使用的异常类型。
        network_error: 网络传输失败时使用的异常类型。
        system_error: 系统错误对应的异常类型。
        app_id: 应用 AppID。
        secret_id: 当前账号的应用密钥。
        mch_id: 商户号。
        result_processor: 处理协议校验后的业务数据的对象。
    """

    response_decoder: ResponseDecoder
    api_class = StoreAPI
    system_codes = (-1,)
    api_error = StoreAPIError
    network_error = StoreNetworkError
    system_error = StoreSystemError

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
        encryption: Optional[EncryptionConfig] = None,
    ) -> None:
        """配置 StoreClient 的调用凭据和 HTTP 连接.

        Args:
            app_id (Optional[str]): 当前应用的 AppID。
            secret_id (Optional[str]): 当前账号的应用密钥。
            mch_id (Optional[str]): 商户号。
            timeout (float): HTTP 请求超时配置。
            http_client (Optional[httpx.Client]): 执行请求的 HTTP 客户端。
            async_http_client (Optional[httpx.AsyncClient]): 供异步请求复用的 HTTP 客户端。
            token_store (Optional[TokenStore]): 缓存访问凭据的存储后端。
            max_retries (int): 最大重试次数。
            encryption (Optional[EncryptionConfig]): 接口加密所需的密钥和证书配置。
        """
        self.app_id = self._configure_encryption(app_id, encryption)
        self.secret_id = secret_id
        self.mch_id = mch_id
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
            from .aio_api._account import StableAccountAPI
        else:
            from .api._account import StableAccountAPI

        return StableAccountAPI(self).get_stable_access_token(force_refresh=False)
