"""微信支付代金券批次的数据模型."""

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
    """发放规则.

    Attributes:
        max_coupons: 优惠券总量上限。
        max_amount: 最高金额。
        max_amount_by_day: 单天预算发放上限。
        max_coupons_per_user: 单个用户可领个数。
        natural_person_limit: 是否开启自然人限制。
        prevent_api_abuse: 是否开启防刷拦截。
    """

    max_coupons: Optional[int]
    max_amount: Optional[int]
    max_amount_by_day: Optional[int]
    max_coupons_per_user: Optional[int]
    natural_person_limit: Optional[bool]
    prevent_api_abuse: Optional[bool]


class PatternInfoFields(RequestFields, total=False):
    """代金券详情页的字段.

    Attributes:
        description: 使用说明。
        merchant_logo: 商户标志。
        merchant_name: 商户名称。
        background_color: 背景色。
        coupon_image: 券详情图片。
        jump_target: 卡包跳转目标。
        mini_program_appid: 小程序 AppID。
        mini_program_path: 小程序页面路径。
    """

    description: Optional[str]
    merchant_logo: Optional[str]
    merchant_name: Optional[str]
    background_color: Optional[str]
    coupon_image: Optional[str]
    jump_target: Optional[str]
    mini_program_appid: Optional[str]
    mini_program_path: Optional[str]


class FixAvailableTimeFields(RequestFields, total=False):
    """固定可用时段.

    Attributes:
        available_week_day: 可用星期。
        begin_time: 开始时间。
        end_time: 结束时间。
    """

    available_week_day: Optional[list[int]]
    begin_time: Optional[int]
    end_time: Optional[int]


class CouponAvailableTimeFields(RequestFields, total=False):
    """优惠券的可用时间.

    Attributes:
        fix_available_time: 固定可用时间。
        second_day_available: 是否次日可用。
        available_time_after_receive: 领取后的可用时间。
    """

    fix_available_time: Optional[FixAvailableTimeFields]
    second_day_available: Optional[bool]
    available_time_after_receive: Optional[int]


class FixedNormalCouponFields(RequestFields, total=False):
    """固定面额代金券规则.

    Attributes:
        coupon_amount: 优惠券金额。
        transaction_minimum: 最低交易限额。
    """

    coupon_amount: Optional[int]
    transaction_minimum: Optional[int]


class LimitCardFields(RequestFields, total=False):
    """限制用卡的规则.

    Attributes:
        name: 名称。
        bin: BIN 编码。
    """

    name: Optional[str]
    bin: Optional[list[str]]


class CouponUseRuleFields(RequestFields, total=False):
    """核销规则.

    Attributes:
        coupon_available_time: 优惠券可用时间。
        fixed_normal_coupon: 固定面额满减券使用规则。
        goods_tag: 订单优惠标记。
        trade_type: 指定支付模式。
        combine_use: 是否可叠加其他优惠。
        available_items: 可核销商品编码。
        unavailable_items: 不参与优惠商品编码。
        available_merchants: 可核销商户号。
        limit_card: 指定银行卡 BIN。
    """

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
    """创建代金券批次的响应数据.

    Attributes:
        stock_id: 批次号。
        create_time: 创建时间。
    """

    stock_id: str = Field(description="批次号")
    create_time: str = Field(description="创建时间")


class CreateStockRequest(BaseRequest):
    """创建代金券批次的请求参数.

    Attributes:
        stock_name: 批次名称，最多 9 个汉字或 20 个字母，须符合微信支付的命名规则。
        comment: 批次备注。
        belong_merchant: 归属商户号。
        available_begin_time: 批次开始时间，采用 RFC 3339 格式。须在当前时间至未来 365 天内，批次有效期最长 90 天。
        available_end_time: 可用时间-结束时间。
        stock_use_rule: 发放规则。
        pattern_info: 代金券详情页。
        coupon_use_rule: 核销规则。
        no_cash: 传 True 使用免充值模式，由商户承担折扣；传 False 使用预充值的营销经费抵扣。
        stock_type: 批次类型。
        out_request_no: 商户单据号。
        ext_info: 扩展属性。
    """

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
        """校验优惠券批次的有效期.

        Returns:
            通过校验的 CreateStockRequest 实例。
        """
        begin = datetime.fromisoformat(self.available_begin_time.replace("Z", "+00:00"))
        end = datetime.fromisoformat(self.available_end_time.replace("Z", "+00:00"))
        if begin.utcoffset() is None or end.utcoffset() is None:
            raise ValueError("代金券批次起止时间须包含时区")
        if not timedelta(0) <= end - begin <= timedelta(days=90):
            raise ValueError("代金券批次有效期须在 90 天以内")
        return self
