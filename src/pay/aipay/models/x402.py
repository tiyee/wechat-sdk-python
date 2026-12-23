"""微信支付智能体支付 x402 支付的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
)


class SkillInfoFields(RequestFields, total=False):
    """技能标识及版本.

    Attributes:
        skill_id: 技能 ID。
        skill_version: 技能版本。
    """

    skill_id: Optional[str]
    skill_version: Optional[str]


class PayDataFields(RequestFields, total=False):
    """智能体支付业务数据.

    Attributes:
        type: 类型。
        value: 字段值。
    """

    type: Optional[str]
    value: Optional[str]


class PayItemsFields(RequestFields, total=False):
    """智能体支付项目.

    Attributes:
        product_id: 商品 ID。
        pay_data: 支付数据。
    """

    product_id: Optional[str]
    pay_data: Optional[PayDataFields]


class PaymentRequiredFields(RequestFields, total=False):
    """预下单信息.

    Attributes:
        skill_info: 技能信息。
        pay_type: 支付类型。
        pay_mode: 支付模式。
        expires_at: 过期时刻。
        pay_items: 支付项目。
    """

    skill_info: Optional[SkillInfoFields]
    pay_type: Optional[str]
    pay_mode: Optional[str]
    expires_at: Optional[str]
    pay_items: Optional[list[PayItemsFields]]


class X402PrepayResponse(BaseResponse):
    """x402 预支付结果.

    Attributes:
        payment_code: 一次性支付凭证。
    """

    payment_code: str = Field(max_length=64, description="一次性支付凭证")


class X402PrepayRequest(BaseRequest):
    """x402 预支付请求参数.

    Attributes:
        payment_required: 预下单信息。
    """

    payment_required: RequestObject[PaymentRequiredFields] = Field(
        description="预下单信息。"
    )
