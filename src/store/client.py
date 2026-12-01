"""Synchronous client for a single WeChat Store account."""

from typing import Optional

import httpx

from .._account_client import AccountTokenSession
from ..core import MemoryTokenStore, TokenStore
from ..core.crypto import EncryptionConfig, _APIEncryptionMixin
from ..core.session import _cached_access_token
from .api._api import StoreAPI
from .api.league_head_supplier import LeagueHeadSupplier
from .api.shop import Shop
from .api.supplier import Supplier
from .api.talent import Talent
from .exceptions import StoreAPIError, StoreNetworkError, StoreSystemError
from .response_decoder import ResponseDecoder
from .result_processor import ResultProcessor


class StoreClient(_APIEncryptionMixin, AccountTokenSession):
    """Four role directories using the calling account's credentials and transport."""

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
        token_store: Optional[TokenStore] = None,
        max_retries: int = 0,
        encryption: Optional[EncryptionConfig] = None,
    ) -> None:
        self.app_id = self._configure_encryption(app_id, encryption)
        self.secret_id = secret_id
        self.mch_id = mch_id
        super().__init__(
            timeout=timeout,
            http_client=http_client,
            token_store=token_store if token_store is not None else MemoryTokenStore(),
            max_retries=max_retries,
        )
        self.response_decoder = ResponseDecoder(self)
        self.result_processor = ResultProcessor(self)
        self.shop = Shop(self)
        self.talent = Talent(self)
        self.league_head_supplier = LeagueHeadSupplier(self)
        self.supplier = Supplier(self)

    def get_access_token(self) -> str:
        """接口英文名：getStableAccessToken

        该接口用于获取当前账号可用的全局 access_token，并按有效期复用凭据。

        :returns: 当前账号的 access_token 字符串。缓存失效时客户端会重新获取。
        :rtype: str
        """
        with self._token_lock:
            return _cached_access_token(
                self,
                lambda: self.shop.api_mgnt.common.get_stable_access_token(
                    force_refresh=False
                ),
            )
