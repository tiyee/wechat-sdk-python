"""微信小程序客户端。"""

import hashlib
import hmac
from typing import Callable, Mapping, Optional

import httpx

from .._account_client import AccountTokenSession
from ..core import MemoryTokenStore, TokenStore
from ..core._callback import DEFAULT_CALLBACK_MAX_SKEW_SECONDS
from ..core.crypto import APIEncryption, EncryptionConfig, _APIEncryptionMixin
from ..core.request import JSON, RequestParser, parse_body
from ..core.responses import ResultT
from .base_api import MiniAppAPI
from .events import Callback
from .exceptions import MiniAppAPIError, MiniAppNetworkError, MiniAppSystemError
from .models.b2b.bill import BillSignatureParams
from .response_decoder import ResponseDecoder
from .result_processor import ResultProcessor
from .security import _json


class MiniAppClient(_APIEncryptionMixin, AccountTokenSession):
    """管理小程序的账号凭据、连接池和请求签名。"""

    response_decoder: ResponseDecoder
    api_class = MiniAppAPI
    system_codes = (-1,)
    api_error = MiniAppAPIError
    network_error = MiniAppNetworkError
    system_error = MiniAppSystemError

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
        app_key: Optional[str] = None,
        b2b_app_key: Optional[str] = None,
        delivery_secrets: Optional[Mapping[str, str]] = None,
        callback_token: Optional[str] = None,
        callback_max_skew_seconds: int = DEFAULT_CALLBACK_MAX_SKEW_SECONDS,
        encoding_aes_key: Optional[str] = None,
        encryption: Optional[EncryptionConfig] = None,
    ):
        if encoding_aes_key is not None and not callback_token:
            raise ValueError("Configure callback_token with encoding_aes_key")
        self.callback = (
            Callback(
                callback_token,
                app_id=app_id
                or (encryption.app_id if isinstance(encryption, APIEncryption) else ""),
                encoding_aes_key=encoding_aes_key,
                callback_max_skew_seconds=callback_max_skew_seconds,
            )
            if callback_token is not None
            else None
        )
        self.app_key = app_key
        self._b2b_app_key = b2b_app_key
        self._delivery_secrets = dict(delivery_secrets or {})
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

    def _check_response_error(self, path, data, status, *, managed_token=None):
        super()._check_response_error(path, data, status, managed_token=managed_token)
        if path.startswith("/cgi-bin/express/local/"):
            self._check_error_code(
                data.get("resultcode", 0),
                data.get("resultmsg", ""),
                status,
            )
        elif path == "/cityservice/getmsgrelation":
            self._check_error_code(
                data.get("err_code", 0), data.get("err_msg", ""), status
            )
        elif path.startswith("/marketing/"):
            message = data.get("errmsg") or data.get("message", "")
            for field in ("ret", "code"):
                self._check_error_code(data.get(field, 0), message, status)

    @staticmethod
    def _session_signature(session_key: Optional[str], signature: Optional[str]) -> str:
        if signature is not None:
            return signature
        if not session_key:
            raise ValueError("Provide session_key or signature")
        return hmac.digest(session_key.encode(), b"", "sha256").hex()

    def _delivery_signature(
        self, shop_id: str, shop_order_id: str, signature: Optional[str]
    ) -> str:
        if signature is not None:
            return signature
        secret = self._delivery_secrets.get(shop_id)
        if not secret:
            raise ValueError(
                "Configure the delivery secret for shopid or provide delivery_sign"
            )
        return hashlib.sha1((shop_id + shop_order_id + secret).encode()).hexdigest()

    @staticmethod
    def _payment_signature(key: str, path: bytes, content: bytes) -> str:
        return hmac.digest(key.encode(), path + b"&" + content, "sha256").hex()

    def _b2b_request(
        self,
        api,
        path: str,
        *,
        asynchronous=False,
        payload: JSON,
        pay_sig: Optional[str],
        result_processor: Callable[[JSON], ResultT],
    ) -> ResultT:
        content = _json(payload)
        if pay_sig is None:
            if not self._b2b_app_key:
                raise ValueError("Configure b2b_app_key or provide pay_sig")
            pay_sig = self._payment_signature(
                self._b2b_app_key, api._url(path).raw_path, content
            )
        request = self.arequest if asynchronous else self.request
        return request(
            "POST",
            path,
            api=api,
            params=BillSignatureParams(pay_sig=pay_sig).to_payload(),
            content=content,
            headers={"Content-Type": "application/json"},
            result_processor=result_processor,
        )

    def _xpay(
        self,
        api,
        path: str,
        payload: JSON,
        params: JSON,
        *,
        asynchronous=False,
        session_key: Optional[str] = None,
        user_signature: bool = False,
        request_parser: Optional[RequestParser] = None,
        result_processor: Callable[[JSON], ResultT],
    ) -> ResultT:
        if request_parser is not None:
            payload = parse_body(payload, request_parser)
        content = _json(payload)
        if self.app_key is not None:
            params["pay_sig"] = self._payment_signature(
                self.app_key, api._url(path).raw_path, content
            )
        if session_key is not None:
            params["signature"] = hmac.digest(
                session_key.encode(), content, "sha256"
            ).hex()
        if "pay_sig" not in params or (user_signature and "signature" not in params):
            raise ValueError("Missing virtual payment signing key or signature")
        request = self.arequest if asynchronous else self.request
        return request(
            "POST",
            path,
            api=api,
            params=params,
            content=content,
            result_processor=result_processor,
            headers={"Content-Type": "application/json"},
        )

    def _fetch_access_token(self, *, asynchronous=False):
        if asynchronous:
            from .aio_api.mp_access_token import MpAccessTokenAPI
        else:
            from .api.mp_access_token import MpAccessTokenAPI

        return MpAccessTokenAPI(self).get_stable_access_token(force_refresh=False)
