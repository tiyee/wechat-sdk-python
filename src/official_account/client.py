"""Client for WeChat official account APIs."""

from functools import partial
from threading import Lock
from typing import Any, Callable, Optional, overload

import httpx

from wechat_sdk.core.responses import ResultT

from .._transport import ClientSession, raise_http_error, send_with_retries
from ..core import MemoryTokenStore, TokenStore
from ..core.crypto import _APIEncryptionMixin
from ..core.response_decoder import decode_body
from ..core.session import _cached_access_token, add_access_token
from .api.apimanage import APIManageAPI
from .api.base import BaseAPI
from .api.customer import Customer
from .api.custommenu import CustomMenuAPI
from .api.draftbox import Draftbox
from .api.invoice import Invoice
from .api.leaving import LeavingAPI
from .api.material import Material
from .api.medicalassistant import MedicalAssistantAPI
from .api.nontaxpay import NonTaxPayAPI
from .api.notify import Notify
from .api.onecode import OneCodeAPI
from .api.openpoc import Openpoc
from .api.public import PublicAPI
from .api.qrcode import Qrcode
from .api.stores import Stores
from .api.usermanage import Usermanage
from .api.webdev import Webdev
from .api.wedata import Wedata
from .base_api import OfficialAccountAPI
from .callback import Callback, CallbackMode
from .exceptions import (
    OfficialAccountAPIError,
    OfficialAccountNetworkError,
    OfficialAccountSystemError,
)
from .response_decoder import ResponseDecoder
from .result_processor import ResultProcessor


class OfficialAccountClient(_APIEncryptionMixin, ClientSession):
    """微信公众号同步客户端，各接口共用连接池和凭据存储。"""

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
        token_store: Optional[TokenStore] = None,
        max_retries: int = 0,
        callback_token: Optional[str] = None,
        encoding_aes_key: Optional[str] = None,
        callback_mode: Optional[CallbackMode] = None,
    ) -> None:
        self._token_lock = Lock()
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
                mode=callback_mode,
            )
            if callback_token is not None
            else None
        )
        super().__init__(
            timeout=timeout,
            http_client=http_client,
            token_store=token_store if token_store is not None else MemoryTokenStore(),
            max_retries=max_retries,
        )
        self.response_decoder = ResponseDecoder(self)
        self.result_processor = ResultProcessor(self)
        self.apimanage = APIManageAPI(self)
        self.base = BaseAPI(self)
        self.customer = Customer(self)
        self.custommenu = CustomMenuAPI(self)
        self.draftbox = Draftbox(self)
        self.invoice = Invoice(self)
        self.leaving = LeavingAPI(self)
        self.material = Material(self)
        self.medicalassistant = MedicalAssistantAPI(self)
        self.nontaxpay = NonTaxPayAPI(self)
        self.notify = Notify(self)
        self.onecode = OneCodeAPI(self)
        self.openpoc = Openpoc(self)
        self.public = PublicAPI(self)
        self.qrcode = Qrcode(self)
        self.stores = Stores(self)
        self.usermanage = Usermanage(self)
        self.webdev = Webdev(self)
        self.wedata = Wedata(self)

    def get_access_token(self) -> str:
        """接口英文名：getStableAccessToken

        该接口用于获取当前账号可用的全局 access_token，并按有效期复用凭据。

        :returns: 当前账号的 access_token 字符串。缓存失效时客户端会重新获取。
        :rtype: str
        """
        with self._token_lock:
            return _cached_access_token(
                self, lambda: self.base.getstableaccesstoken(force_refresh=False)
            )

    def _oauth_token_key(self, openid: str) -> str:
        appid = self._require_credential("app_id")
        return f"oauth_access_token:{appid}:{openid}"

    def _store_oauth_token(self, openid: str, token: str) -> None:
        if openid and token:
            self.token_store.set(self._oauth_token_key(openid), token)

    def _oauth_token(self, openid: str) -> str:
        token = self.token_store.get(self._oauth_token_key(openid))
        if not token:
            raise ValueError("Obtain a web OAuth access token for this OpenID first")
        return token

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
