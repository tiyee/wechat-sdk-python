"""Client for WeChat Channels APIs."""

from typing import Optional

import httpx

from .._account_client import AccountTokenSession
from ..core import MemoryTokenStore, TokenStore
from ..core.crypto import EncryptionConfig, _APIEncryptionMixin
from .api._api import ChannelsAPI
from .exceptions import ChannelsAPIError, ChannelsNetworkError, ChannelsSystemError
from .response_decoder import ResponseDecoder
from .result_processor import ResultProcessor


class ChannelsClient(_APIEncryptionMixin, AccountTokenSession):
    """Credentials and HTTP transport for a WeChat Channels account."""

    response_decoder: ResponseDecoder
    api_class = ChannelsAPI
    system_codes = (-1,)
    api_error = ChannelsAPIError
    network_error = ChannelsNetworkError
    system_error = ChannelsSystemError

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
            from .aio_api.basic import BasicAPI
        else:
            from .api.basic import BasicAPI

        return BasicAPI(self).get_stable_access_token(force_refresh=False)
