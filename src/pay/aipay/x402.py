"""SkillHub x402 preorder using developer-platform credentials."""

import base64
import re
from dataclasses import dataclass
from typing import Any, Callable, overload

import httpx
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import ResultT, response_parser
from wechat_sdk.pay.aipay.models.x402 import X402PrepayRequest, X402PrepayResponse

from ..._transport import ClientSession, send_http
from ...core import BaseWeChatAPI
from ..result_processor import PAY_SYSTEM_CODES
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


class PreorderAPI(BaseWeChatAPI["X402Client"]):
    BASE_URL = "https://aipay.wxpapp.weixin.qq.com/"

    def __init__(self, client: "X402Client") -> None:
        if not isinstance(client, X402Client):
            raise TypeError(
                f"PreorderAPI requires X402Client, got {type(client).__name__}"
            )
        super().__init__(client)

    @validate_request
    def prepay(self, *, payment_required: dict) -> X402PrepayResponse:
        """接口英文名：POST /aipay/preorder

        该接口用于将已有支付信息换取 x402 一次性支付凭证。

        :param payment_required: 预下单信息。

            - skill_info（对象，Skill 信息）
            - pay_type（str，支付类型）
            - pay_mode（str，付费方式）
            - expires_at（str，授权超时时间）
            - pay_items（对象列表，支付信息列表）

        :type payment_required: dict
        :returns: X402PrepayResponse 对象中的 payment_code 表示一次性支付凭证。
        :rtype: X402PrepayResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4035576740.md
        """
        return self._request(
            "POST",
            "/aipay/preorder",
            json=X402PrepayRequest(payment_required=payment_required).to_payload(),
            result_processor=response_parser(X402PrepayResponse),
        )


class X402Client(ClientSession):
    api_class = PreorderAPI
    api_error = X402APIError
    system_codes = PAY_SYSTEM_CODES
    network_error = X402NetworkError
    system_error = X402SystemError

    def __init__(
        self, *, credential: X402Credential, http_client=None, timeout: float = 10
    ):
        super().__init__(http_client=http_client, timeout=timeout)
        self.response_decoder = ResponseDecoder(self)
        self.result_processor = ResultProcessor(self)
        self._credential = credential
        self.preorder = PreorderAPI(self)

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
        url = (api or self.api_class)._url(path)
        headers = httpx.Headers(options.pop("headers", {}))
        if "Authorization" in headers or "Host" in headers:
            raise ValueError("Authorization and Host are managed by X402Client")
        headers.setdefault("Accept", "application/json")
        request = build_payment_request(
            self._client, method, url, headers=headers, **options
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
        response = send_http(self, self._client.send, request, follow_redirects=False)
        return self._handle_result(
            response,
            method=method,
            url=url,
            response_decoder=response_decoder,
            result_processor=result_processor,
        )

    def _parse_response(self, response, path, *, response_decoder=None):
        return self.result_processor.parse_response(response, response_decoder)
