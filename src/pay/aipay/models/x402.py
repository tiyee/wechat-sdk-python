from typing import Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
)


class SkillInfoFields(RequestFields, total=False):
    skill_id: Optional[str]
    skill_version: Optional[str]


class PayDataFields(RequestFields, total=False):
    type: Optional[str]
    value: Optional[str]


class PayItemsFields(RequestFields, total=False):
    product_id: Optional[str]
    pay_data: Optional[PayDataFields]


class PaymentRequiredFields(RequestFields, total=False):
    skill_info: Optional[SkillInfoFields]
    pay_type: Optional[str]
    pay_mode: Optional[str]
    expires_at: Optional[str]
    pay_items: Optional[list[PayItemsFields]]


class X402PrepayResponse(BaseResponse):
    payment_code: str = Field(max_length=64, description="一次性支付凭证")


class X402PrepayRequest(BaseRequest):
    payment_required: RequestObject[PaymentRequiredFields] = Field(
        description="预下单信息。"
    )
