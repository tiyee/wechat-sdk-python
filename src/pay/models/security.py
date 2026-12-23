"""微信支付安全的数据模型."""

from typing import Optional

from pydantic import Field

from ...core.models import BaseRequest, BaseResponse


class EchoResponse(BaseResponse):
    """测试商户签名、验签和敏感字段加解密的响应数据.

    Attributes:
        echo_message: 回显信息。
        encrypted_echo_message: 商户证书加密回显信息。
    """

    echo_message: str = Field(description="回显信息")
    encrypted_echo_message: Optional[str] = Field(
        None, description="商户证书加密回显信息"
    )


class EchoRequest(BaseRequest):
    """测试商户签名、验签和敏感字段加解密的请求参数.

    Attributes:
        notify_url: 商户回调地址。
        echo_message: 回显信息。
        encrypted_echo_message: 平台证书或微信支付公钥加密测试字段。
    """

    notify_url: Optional[str] = Field(None, description="商户回调地址。")
    echo_message: str = Field(description="回显信息。")
    encrypted_echo_message: Optional[str] = Field(
        None, description="平台证书或微信支付公钥加密测试字段。"
    )
