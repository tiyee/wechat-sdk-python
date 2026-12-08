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
    developer_id: str
    pub_key_id: str
    private_key: rsa.RSAPrivateKey
    developer_platform: str = "SKILLHUB"

    def __post_init__(self):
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
    BASE_URL = "https://aipay.wxpapp.weixin.qq.com/"


class X402Client(PayJSONSession):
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
        return self._parse_payment_response(response, response_decoder)
