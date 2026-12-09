from datetime import datetime, timedelta
from typing import Optional

from pydantic import Field, model_validator

from .....core.models import (
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
)


class StockUseRuleFields(RequestFields, total=False):
    max_coupons: Optional[int]
    max_amount: Optional[int]
    max_amount_by_day: Optional[int]
    max_coupons_per_user: Optional[int]
    natural_person_limit: Optional[bool]
    prevent_api_abuse: Optional[bool]


class PatternInfoFields(RequestFields, total=False):
    description: Optional[str]
    merchant_logo: Optional[str]
    merchant_name: Optional[str]
    background_color: Optional[str]
    coupon_image: Optional[str]
    jump_target: Optional[str]
    mini_program_appid: Optional[str]
    mini_program_path: Optional[str]


class FixAvailableTimeFields(RequestFields, total=False):
    available_week_day: Optional[list[int]]
    begin_time: Optional[int]
    end_time: Optional[int]


class CouponAvailableTimeFields(RequestFields, total=False):
    fix_available_time: Optional[FixAvailableTimeFields]
    second_day_available: Optional[bool]
    available_time_after_receive: Optional[int]


class FixedNormalCouponFields(RequestFields, total=False):
    coupon_amount: Optional[int]
    transaction_minimum: Optional[int]


class LimitCardFields(RequestFields, total=False):
    name: Optional[str]
    bin: Optional[list[str]]


class CouponUseRuleFields(RequestFields, total=False):
    coupon_available_time: Optional[CouponAvailableTimeFields]
    fixed_normal_coupon: Optional[FixedNormalCouponFields]
    goods_tag: Optional[list[str]]
    trade_type: Optional[list[str]]
    combine_use: Optional[bool]
    available_items: Optional[list[str]]
    unavailable_items: Optional[list[str]]
    available_merchants: Optional[list[str]]
    limit_card: Optional[LimitCardFields]


class CreateStockResponse(BaseResponse):
    stock_id: str = Field(description="批次号")
    create_time: str = Field(description="创建时间")


class CreateStockRequest(BaseRequest):
    stock_name: str = Field(
        max_length=20,
        pattern=r"^(?:[^\p{Han}]*\p{Han}){0,9}[^\p{Han}]*$",
        description="批次名称，最多 9 个汉字或 20 个字母，须符合微信支付的命名规则。",
    )
    comment: Optional[str] = Field(None, description="批次备注。")
    belong_merchant: str = Field(description="归属商户号。")
    available_begin_time: str = Field(
        description="批次开始时间，采用 RFC 3339 格式。须在当前时间至未来 365 天内，批次有效期最长 90 天。"
    )
    available_end_time: str = Field(description="可用时间-结束时间。")
    stock_use_rule: RequestObject[StockUseRuleFields] = Field(description="发放规则。")
    pattern_info: Optional[RequestObject[PatternInfoFields]] = Field(
        None, description="代金券详情页。"
    )
    coupon_use_rule: RequestObject[CouponUseRuleFields] = Field(
        description="核销规则。"
    )
    no_cash: bool = Field(
        description="传 True 使用免充值模式，由商户承担折扣；传 False 使用预充值的营销经费抵扣。"
    )
    stock_type: str = Field(description="批次类型。")
    out_request_no: str = Field(description="商户单据号。")
    ext_info: Optional[str] = Field(None, description="扩展属性。")

    @model_validator(mode="after")
    def check_validity_period(self):
        begin = datetime.fromisoformat(self.available_begin_time.replace("Z", "+00:00"))
        end = datetime.fromisoformat(self.available_end_time.replace("Z", "+00:00"))
        if begin.utcoffset() is None or end.utcoffset() is None:
            raise ValueError("代金券批次起止时间须包含时区")
        if not timedelta(0) <= end - begin <= timedelta(days=90):
            raise ValueError("代金券批次有效期须在 90 天以内")
        return self
