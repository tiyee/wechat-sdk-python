"""微信支付事件通知的数据模型."""

from typing import Optional

from pydantic import Field

from ...core.models import BaseResponse, JSONValue


class EncryptedResource(BaseResponse):
    """通知中的加密资源的字段.

    Attributes:
        algorithm: 资源加密算法。
        ciphertext: 加密后的资源密文。
        nonce: 解密通知资源使用的随机串。
        associated_data: 解密资源时使用的附加认证数据。
        original_type: 原始资源类型。
    """

    algorithm: str = Field(description="资源加密算法")
    ciphertext: str = Field(description="加密后的资源密文")
    nonce: str = Field(description="解密通知资源使用的随机串")
    associated_data: Optional[str] = Field(
        None, description="解密资源时使用的附加认证数据"
    )
    original_type: Optional[str] = Field(None, description="原始资源类型")


class PaymentNotification(BaseResponse):
    """解密后的微信支付通知.

    Attributes:
        id: 微信支付通知的唯一标识。
        event_type: 通知事件类型。
        resource_type: 通知资源类型。
        resource: 通知中的加密资源。
        create_time: 创建时间。
        summary: 通知摘要。
        plaintext: 解密的业务对象，字段随支付、退款、转账等事件而变化。
    """

    id: str = Field(description="微信支付通知的唯一标识")
    event_type: str = Field(description="通知事件类型")
    resource_type: str = Field(description="通知资源类型")
    resource: EncryptedResource = Field(description="通知中的加密资源")
    create_time: Optional[str] = Field(None, description="创建时间")
    summary: Optional[str] = Field(None, description="通知摘要")
    plaintext: dict[str, JSONValue] = Field(
        description="解密的业务对象，字段随支付、退款、转账等事件而变化。"
    )
