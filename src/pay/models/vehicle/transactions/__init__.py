"""微信支付车主服务支付交易的数据模型."""

from typing import Optional

from pydantic import Field

from .....core.models import BaseResponse
from ._shared import (
    GetOrderParkingInfo,
    GetOrderPayer,
    GetOrderPromotionDetail,
)


class GetOrderAmount(BaseResponse):
    """订单金额信息.

    Attributes:
        total: 订单金额，单位为分。
        currency: 货币类型。
        payer_total: 用户实际支付金额，单位为分。
        discount_total: 折扣。
    """

    total: int = Field(ge=0, description="订单金额，单位为分")
    currency: Optional[str] = Field(None, max_length=16, description="货币类型")
    payer_total: Optional[int] = Field(
        None, ge=0, description="用户实际支付金额，单位为分"
    )
    discount_total: Optional[int] = Field(None, description="折扣")


class GetOrderResponse(BaseResponse):
    """查询订单的响应数据.

    Attributes:
        app_id: 公众账号ID。协议字段为 appid。
        sp_mch_id: 商户号。协议字段为 sp_mchid。
        description: 服务描述。
        create_time: 订单创建时间。
        out_trade_no: 商户订单号。
        transaction_id: 微信支付订单号。
        trade_state: 交易状态。
        trade_state_description: 交易状态描述。
        success_time: 支付完成时间。
        bank_type: 付款银行。
        user_repaid: 用户是否已还款。
        attach: 附加数据。
        trade_scene: 交易场景。
        parking_info: 停车场景信息。
        payer: 支付者信息。
        amount: 订单金额信息。
        promotion_detail: 优惠信息。
    """

    app_id: str = Field(alias="appid", max_length=32, description="公众账号ID")
    sp_mch_id: str = Field(alias="sp_mchid", max_length=32, description="商户号")
    description: str = Field(max_length=128, description="服务描述")
    create_time: str = Field(max_length=32, description="订单创建时间")
    out_trade_no: str = Field(max_length=32, description="商户订单号")
    transaction_id: Optional[str] = Field(
        None, max_length=32, description="微信支付订单号"
    )
    trade_state: str = Field(max_length=32, description="交易状态")
    trade_state_description: Optional[str] = Field(
        None, max_length=256, description="交易状态描述"
    )
    success_time: Optional[str] = Field(None, max_length=32, description="支付完成时间")
    bank_type: Optional[str] = Field(None, max_length=16, description="付款银行")
    user_repaid: Optional[str] = Field(None, max_length=1, description="用户是否已还款")
    attach: Optional[str] = Field(None, max_length=128, description="附加数据")
    trade_scene: str = Field(max_length=32, description="交易场景")
    parking_info: Optional[GetOrderParkingInfo] = Field(
        None, description="停车场景信息"
    )
    payer: GetOrderPayer = Field(description="支付者信息")
    amount: GetOrderAmount = Field(description="订单金额信息")
    promotion_detail: Optional[list[GetOrderPromotionDetail]] = Field(
        None, description="优惠信息"
    )
