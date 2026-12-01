from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest


class UserPaymentSignatureParams(BaseRequest):
    signature: Optional[str] = Field(None, description="用户态签名")
    pay_sig: Optional[str] = Field(None, description="支付签名")


class PaymentSignatureParams(BaseRequest):
    pay_sig: Optional[str] = Field(None, description="支付签名")
