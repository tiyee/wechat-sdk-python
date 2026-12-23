"""SkillHub x402 preorder using developer-platform credentials."""

import base64
import re
from dataclasses import dataclass
from functools import partial
from typing import Any, Callable, overload

import httpx
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa

from ...core import BaseWeChatAPI
from ...core.responses import ResultT
from .._session import PAY_SYSTEM_CODES, PayJSONSession
from ..utils._payment import build_payment_request, signature_input
from .exceptions import X402APIError, X402NetworkError, X402SystemError
from .response_decoder import ResponseDecoder
from .result_processor import ResultProcessor


@dataclass(frozen=True)
class X402Credential:
    """调用微信智能体支付服务的账号凭据.

    Attributes:
        developer_id: 开发者 ID。
        pub_key_id: 公钥 ID。
        private_key: 私钥。
        developer_platform: 开发平台。
    """

    developer_id: str
    pub_key_id: str
    private_key: rsa.RSAPrivateKey
    developer_platform: str = "SKILLHUB"

    def __post_init__(self):
        """校验初始化后的凭据配置."""
        if self.developer_platform != "SKILLHUB" or not all(
            re.fullmatch(r"[A-Za-z0-9._-]+", v)
            for v in (self.developer_id, self.pub_key_id)
        ):
            raise ValueError("Invalid x402 developer credential")
        if (
            not isinstance(self.private_key, rsa.RSAPrivateKey)
            or self.private_key.key_size != 2048
        ):
            raise ValueError("x402 requires a 2048-bit RSA private key")


class X402API(BaseWeChatAPI["X402Client"]):
    """智能体支付接口的基础资源.

    Attributes:
        BASE_URL: 接口请求的基础地址。
    """

    BASE_URL = "https://aipay.wxpapp.weixin.qq.com/"


class X402Client(PayJSONSession):
    """管理智能体支付凭据并处理请求和响应.

    Attributes:
        api_class: 请求使用的默认资源类。
        api_error: 微信返回业务错误时使用的异常类型。
        system_codes: 按系统异常处理的微信错误码。
        network_error: 网络传输失败时使用的异常类型。
        system_error: 系统错误对应的异常类型。
        response_decoder: 响应解码器。
        result_processor: 处理协议校验后的业务数据的对象。
    """

    api_class = X402API
    api_error = X402APIError
    system_codes = PAY_SYSTEM_CODES
    network_error = X402NetworkError
    system_error = X402SystemError

    def __init__(
        self,
        *,
        credential: X402Credential,
        http_client=None,
        async_http_client=None,
        timeout: float = 10,
    ):
        """配置 X402Client 的调用凭据和 HTTP 连接.

        Args:
            credential (X402Credential): 请求所用的凭据类型。
            http_client: 执行请求的 HTTP 客户端。
            async_http_client: 供异步请求复用的 HTTP 客户端。
            timeout (float): HTTP 请求超时配置。
        """
        super().__init__(
            http_client=http_client,
            async_http_client=async_http_client,
            timeout=timeout,
        )
        self.response_decoder = ResponseDecoder()
        self.result_processor = ResultProcessor(self.system_error)
        self._credential = credential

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
        method,
        path,
        *,
        api=None,
        response_decoder=None,
        result_processor=None,
        **options,
    ):
        """向微信接口发送请求并处理响应.

        Args:
            method: HTTP 请求方法。
            path: 接口相对路径。
            api: 提供域名和路径校验的资源类。
            response_decoder: 将 HTTP 响应解码为业务数据的函数。
            result_processor: 协议校验成功后调用的结果处理器。
            **options: 本次请求的查询参数、正文、请求头等选项。

        Returns:
            解码后的响应或结果处理器返回的对象。
        """
        return self._payment_request(
            False,
            method,
            path,
            api=api,
            response_decoder=response_decoder,
            result_processor=result_processor,
            **options,
        )

    async def _arequest(self, method, path, **options):
        """异步发送接口请求并处理响应.

        Args:
            method: HTTP 请求方法。
            path: 接口相对路径。
            **options: 本次请求的查询参数、正文、请求头等选项。

        Returns:
            解码后的响应或结果处理器返回的对象。
        """
        return await self._payment_request(True, method, path, **options)

    def _payment_request(
        self,
        asynchronous,
        method,
        path,
        *,
        api=None,
        response_decoder=None,
        result_processor=None,
        **options,
    ):
        """构造支付请求并校验返回结果.

        Args:
            asynchronous: 是否使用异步请求。
            method: HTTP 请求方法。
            path: 接口相对路径。
            api: 提供域名和路径校验的资源类。
            response_decoder: 将 HTTP 响应解码为业务数据的函数。
            result_processor: 协议校验成功后调用的结果处理器。
            **options: 本次请求的查询参数、正文、请求头等选项。

        Returns:
            处理器转换后的业务结果，异步调用时为相应的可等待对象。
        """
        url = (api or self.api_class)._url(path)
        headers = httpx.Headers(options.pop("headers", {}))
        if "Authorization" in headers or "Host" in headers:
            raise ValueError("Authorization and Host are managed by X402Client")
        headers.setdefault("Accept", "application/json")
        http_client = self._async_client if asynchronous else self._client
        request = build_payment_request(
            http_client, method, url, headers=headers, **options
        )
        timestamp, nonce, message = signature_input(request)
        key = self._credential
        signature = base64.b64encode(
            key.private_key.sign(message, padding.PKCS1v15(), hashes.SHA256())
        ).decode()
        request.headers["Authorization"] = (
            f'SKILLHUB-SHA256-RSA2048 developer_platform="{key.developer_platform}",'
            f'developer_id="{key.developer_id}",pub_key_id="{key.pub_key_id}",nonce_str="{nonce}",'
            f'timestamp="{timestamp}",signature="{signature}"'
        )
        handle_response = partial(
            self._handle_result,
            method=method,
            url=url,
            response_decoder=response_decoder,
            result_processor=result_processor,
        )
        return self._exchange(
            asynchronous,
            handle_response,
            http_client.send,
            request,
            follow_redirects=False,
        )

    def _parse_response(self, response, path, *, response_decoder=None):
        """解码响应正文并检查协议错误.

        Args:
            response: 原始 HTTP 响应。
            path: 接口相对路径。
            response_decoder: 将 HTTP 响应解码为业务数据的函数。

        Returns:
            协议校验通过后的业务数据。
        """
        return self._parse_payment_response(response, response_decoder)
