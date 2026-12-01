"""Client for WeChat official account APIs."""

from time import time
from typing import Optional

import httpx

from .._account_client import AccountTokenSession
from ..core import MemoryTokenStore, TokenStore
from ..core._callback import DEFAULT_CALLBACK_MAX_SKEW_SECONDS
from ..core.crypto import _APIEncryptionMixin
from ..core.session import _cached_access_token
from .api.api_manage import APIManageAPI
from .api.base import BaseAPI
from .api.custom_menu import CustomMenuAPI
from .api.customer import Customer
from .api.draft_box import DraftBox
from .api.invoice import Invoice
from .api.leaving import LeavingAPI
from .api.material import Material
from .api.medical_assistant import MedicalAssistantAPI
from .api.non_tax_pay import NonTaxPayAPI
from .api.notify import Notify
from .api.one_code import OneCodeAPI
from .api.open_poc import OpenPoc
from .api.public import PublicAPI
from .api.qr_code import QrCode
from .api.stores import Stores
from .api.user_manage import UserManage
from .api.we_data import WeData
from .api.web_dev import WebDev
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
        callback_max_skew_seconds: int = DEFAULT_CALLBACK_MAX_SKEW_SECONDS,
        encoding_aes_key: Optional[str] = None,
        callback_mode: Optional[CallbackMode] = None,
    ) -> None:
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
            token_store=token_store if token_store is not None else MemoryTokenStore(),
            max_retries=max_retries,
        )
        self.response_decoder = ResponseDecoder(self)
        self.result_processor = ResultProcessor(self)
        self.api_manage = APIManageAPI(self)
        self.base = BaseAPI(self)
        self.customer = Customer(self)
        self.custom_menu = CustomMenuAPI(self)
        self.draft_box = DraftBox(self)
        self.invoice = Invoice(self)
        self.leaving = LeavingAPI(self)
        self.material = Material(self)
        self.medical_assistant = MedicalAssistantAPI(self)
        self.non_tax_pay = NonTaxPayAPI(self)
        self.notify = Notify(self)
        self.one_code = OneCodeAPI(self)
        self.open_poc = OpenPoc(self)
        self.public = PublicAPI(self)
        self.qr_code = QrCode(self)
        self.stores = Stores(self)
        self.user_manage = UserManage(self)
        self.web_dev = WebDev(self)
        self.we_data = WeData(self)

    def get_access_token(self) -> str:
        """接口英文名：getStableAccessToken

        该接口用于获取当前账号可用的全局 access_token，并按有效期复用凭据。

        :returns: 当前账号的 access_token 字符串。缓存失效时客户端会重新获取。
        :rtype: str
        """
        with self._token_lock:
            return _cached_access_token(
                self, lambda: self.base.get_stable_access_token(force_refresh=False)
            )

    def _oauth_token_key(self, open_id: str) -> str:
        app_id = self._require_credential("app_id")
        return f"oauth_access_token:{app_id}:{open_id}"

    def _store_oauth_token(
        self, open_id: str, token: str, expires_in: int = 7200
    ) -> None:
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
