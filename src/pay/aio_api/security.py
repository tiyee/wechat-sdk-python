# Generated from src/pay/api/security.py by tools/generate_aio_api.py.
from typing import Optional

from ...core.request import validate_request
from ...core.responses import response_parser
from .._resource import PayResource
from ..models.security import EchoRequest, EchoResponse


class SecurityAPI(PayResource):
    @validate_request
    async def echo(
        self,
        *,
        notify_url: Optional[str] = None,
        echo_message: str,
        encrypted_echo_message: Optional[str] = None,
    ) -> EchoResponse:
        """接口英文名：POST /v3/security/echo

        该接口用于测试商户签名、验签和敏感字段加解密。

        :param notify_url: 商户回调地址。
        :type notify_url: Optional[str]
        :param echo_message: 回显信息。
        :type echo_message: str
        :param encrypted_echo_message: 待加密的回显原文，由 Client 使用微信支付平台公钥或证书公钥加密。
        :type encrypted_echo_message: Optional[str]
        :returns: EchoResponse 对象，包含 echo_message、encrypted_echo_message。
        :rtype: EchoResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4014551946.md
        """
        return await self.client._sensitive_request(
            "POST",
            self._url("/v3/security/echo"),
            EchoRequest(
                notify_url=notify_url,
                echo_message=echo_message,
                encrypted_echo_message=encrypted_echo_message,
            ).to_payload(),
            ("encrypted_echo_message",),
            asynchronous=True,
            result_processor=response_parser(EchoResponse),
        )
