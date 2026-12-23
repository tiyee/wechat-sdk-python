"""小程序虚拟支付签名的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest


class UserPaymentSignatureParams(BaseRequest):
    """用户支付签名参数.

    Attributes:
        signature: 用户态签名。
        pay_sig: 支付签名。
    """

    signature: Optional[str] = Field(None, description="用户态签名")
    pay_sig: Optional[str] = Field(None, description="支付签名")


class PaymentSignatureParams(BaseRequest):
    """支付签名参数.

    Attributes:
        pay_sig: 支付签名。
    """

    pay_sig: Optional[str] = Field(None, description="支付签名")
