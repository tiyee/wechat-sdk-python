from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse


class EchoResponse(BaseResponse):
    echo_message: str = Field(description="回显信息")
    encrypted_echo_message: Optional[str] = Field(
        None, description="商户证书加密回显信息"
    )


class EchoRequest(BaseRequest):
    notify_url: Optional[str] = Field(None, description="商户回调地址。")
    echo_message: str = Field(description="回显信息。")
    encrypted_echo_message: Optional[str] = Field(
        None, description="平台证书或微信支付公钥加密测试字段。"
    )
