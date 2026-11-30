from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseResponse, JSONValue


class EncryptedResource(BaseResponse):
    algorithm: str = Field(description="资源加密算法")
    ciphertext: str = Field(description="加密后的资源密文")
    nonce: str = Field(description="解密通知资源使用的随机串")
    associated_data: Optional[str] = Field(
        None, description="解密资源时使用的附加认证数据"
    )
    original_type: Optional[str] = Field(None, description="原始资源类型")


class PaymentNotification(BaseResponse):
    id: str = Field(description="微信支付通知的唯一标识")
    event_type: str = Field(description="通知事件类型")
    resource_type: str = Field(description="通知资源类型")
    resource: EncryptedResource = Field(description="通知中的加密资源")
    create_time: Optional[str] = Field(None, description="创建时间")
    summary: Optional[str] = Field(None, description="通知摘要")
    plaintext: dict[str, JSONValue] = Field(
        description="解密的业务对象，字段随支付、退款、转账等事件而变化。"
    )
