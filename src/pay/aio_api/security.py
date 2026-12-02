# Generated from src/pay/api/security.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import PayResource
from wechat_sdk.pay.models.security import EchoRequest, EchoResponse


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
        :param encrypted_echo_message: 平台证书或微信支付公钥加密测试字段。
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
