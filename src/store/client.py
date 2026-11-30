"""Synchronous client for a single WeChat Store account."""

from functools import partial
from threading import Lock
from typing import Any, Callable, Optional, overload

import httpx

from wechat_sdk.core.responses import ResultT

from .._transport import ClientSession, raise_http_error, send_with_retries
from ..core import MemoryTokenStore, TokenStore
from ..core.crypto import EncryptionConfig, _APIEncryptionMixin
from ..core.response_decoder import decode_body
from ..core.session import _cached_access_token, add_access_token
from .api._api import StoreAPI
from .api.leagueheadsupplier import LeagueHeadSupplier
from .api.shop import Shop
from .api.supplier import Supplier
from .api.talent import Talent
from .exceptions import StoreAPIError, StoreNetworkError, StoreSystemError
from .response_decoder import ResponseDecoder
from .result_processor import ResultProcessor


class StoreClient(_APIEncryptionMixin, ClientSession):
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
        self._token_lock = Lock()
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
        self.leagueheadsupplier = LeagueHeadSupplier(self)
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
                lambda: self.shop.apimgnt.common.getstableaccesstoken(
                    force_refresh=False
                ),
            )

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
        url = (api or self.api_class)._url(path)
        if options.pop("follow_redirects", False):
            raise ValueError("WeChat API requests cannot follow redirects")
        if inject_access_token:
            add_access_token(self, url, options, self.get_access_token)
        handle_response = partial(
            self._handle_result,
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

    def _parse_response(self, response, path, **options):
        data = decode_body(self, response, **options)
        if isinstance(data, dict):
            self.result_processor.check_error(path, data, response.status_code)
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
