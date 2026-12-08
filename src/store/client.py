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
    """Credentials and HTTP transport for a WeChat Store account."""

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
        if asynchronous:
            from .aio_api._account import StableAccountAPI
        else:
            from .api._account import StableAccountAPI

        return StableAccountAPI(self).get_stable_access_token(force_refresh=False)
