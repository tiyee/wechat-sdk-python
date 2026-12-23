"""微信小程序客户端."""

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
    """管理小程序的账号凭据、连接池和请求签名.

    Attributes:
        response_decoder: 响应解码器。
        api_class: 请求使用的默认资源类。
        system_codes: 按系统异常处理的微信错误码。
        api_error: 微信返回业务错误时使用的异常类型。
        network_error: 网络传输失败时使用的异常类型。
        system_error: 系统错误对应的异常类型。
        callback: 微信推送回调处理器。
        app_key: 应用签名密钥。
        app_id: 应用 AppID。
        secret_id: 当前账号的应用密钥。
        mch_id: 商户号。
        result_processor: 处理协议校验后的业务数据的对象。
    """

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
        """配置 MiniAppClient 的调用凭据和 HTTP 连接.

        Args:
            app_id (Optional[str]): 当前应用的 AppID。
            secret_id (Optional[str]): 当前账号的应用密钥。
            mch_id (Optional[str]): 商户号。
            timeout (float): HTTP 请求超时配置。
            http_client (Optional[httpx.Client]): 执行请求的 HTTP 客户端。
            async_http_client (Optional[httpx.AsyncClient]): 供异步请求复用的 HTTP 客户端。
            token_store (Optional[TokenStore]): 缓存访问凭据的存储后端。
            max_retries (int): 最大重试次数。
            app_key (Optional[str]): 应用签名密钥。
            b2b_app_key (Optional[str]): 小程序 B2B 支付密钥。
            delivery_secrets (Optional[Mapping[str, str]]): 按配送服务商区分的密钥。
            callback_token (Optional[str]): 微信回调配置中的 Token。
            callback_max_skew_seconds (int): 回调时间戳允许的最大偏差秒数。
            encoding_aes_key (Optional[str]): 微信后台配置的 EncodingAESKey。
            encryption (Optional[EncryptionConfig]): 接口加密所需的密钥和证书配置。
        """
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
        """检查当前接口的业务错误并处理失效凭据.

        Args:
            path: 接口相对路径。
            data: 待处理的数据。
            status: HTTP 状态码。
            managed_token: 当前请求由客户端注入的凭据。
        """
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
        """取得当前用户的会话签名.

        Args:
            session_key (Optional[str]): 用户会话密钥。
            signature (Optional[str]): 待校验或传入的签名。

        Returns:
            str: 用户会话签名字符串。
        """
        if signature is not None:
            return signature
        if not session_key:
            raise ValueError("Provide session_key or signature")
        return hmac.digest(session_key.encode(), b"", "sha256").hex()

    def _delivery_signature(
        self, shop_id: str, shop_order_id: str, signature: Optional[str]
    ) -> str:
        """生成配送服务签名.

        Args:
            shop_id (str): 店铺 ID。
            shop_order_id (str): 店铺订单号。
            signature (Optional[str]): 待校验或传入的签名。

        Returns:
            str: 配送签名字符串。
        """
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
        """生成支付请求签名.

        Args:
            key (str): 键名。
            path (bytes): 接口相对路径。
            content (bytes): 响应正文。

        Returns:
            str: 支付签名字符串。
        """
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
        """发送小程序 B2B 支付请求.

        Args:
            api: 提供域名和路径校验的资源类。
            path (str): 接口相对路径。
            asynchronous: 是否使用异步请求。
            payload (JSON): 待发送的业务数据。
            pay_sig (Optional[str]): 支付签名。
            result_processor (Callable[[JSON], ResultT]): 协议校验成功后调用的结果处理器。

        Returns:
            ResultT: 处理器转换后的业务结果，异步调用时为相应的可等待对象。
        """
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
        """发送小程序虚拟支付请求.

        Args:
            api: 提供域名和路径校验的资源类。
            path (str): 接口相对路径。
            payload (JSON): 待发送的业务数据。
            params (JSON): URL 查询参数。
            asynchronous: 是否使用异步请求。
            session_key (Optional[str]): 用户会话密钥。
            user_signature (bool): 用户签名。
            request_parser (Optional[RequestParser]): 用于校验和转换请求体的函数。
            result_processor (Callable[[JSON], ResultT]): 协议校验成功后调用的结果处理器。

        Returns:
            ResultT: 处理器转换后的业务结果，异步调用时为相应的可等待对象。
        """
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
        """向微信获取新的稳定访问凭据.

        Args:
            asynchronous: 是否使用异步请求。

        Returns:
            微信返回的凭据响应，异步调用时为对应的可等待对象。
        """
        if asynchronous:
            from .aio_api.mp_access_token import MpAccessTokenAPI
        else:
            from .api.mp_access_token import MpAccessTokenAPI

        return MpAccessTokenAPI(self).get_stable_access_token(force_refresh=False)
