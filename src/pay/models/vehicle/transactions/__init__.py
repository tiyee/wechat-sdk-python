from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseResponse
from wechat_sdk.pay.models.vehicle.transactions._shared import (
    GetOrderParkingInfo,
    GetOrderPayer,
    GetOrderPromotionDetail,
)


class GetOrderAmount(BaseResponse):
    total: int = Field(ge=0, description="订单金额，单位为分")
    currency: Optional[str] = Field(None, max_length=16, description="货币类型")
    payer_total: Optional[int] = Field(
        None, ge=0, description="用户实际支付金额，单位为分"
    )
    discount_total: Optional[int] = Field(None, description="折扣")


class GetOrderResponse(BaseResponse):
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
