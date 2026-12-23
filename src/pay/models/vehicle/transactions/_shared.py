"""微信支付交易公共字段的数据模型."""

from typing import Optional

from pydantic import Field

from .....core.models import BaseResponse


class GetOrderParkingInfo(BaseResponse):
    """订单关联的停车信息.

    Attributes:
        parking_id: 入场ID。
        plate_number: 车牌号。
        plate_color: 车牌颜色。
        start_time: 入场时间。
        end_time: 出场时间。
        parking_name: 停车场名称。
        charging_duration: 计费时长，单位为秒。
        device_id: 停车场设备ID。
    """

    parking_id: str = Field(max_length=32, description="入场ID")
    plate_number: str = Field(max_length=32, description="车牌号")
    plate_color: str = Field(description="车牌颜色")
    start_time: str = Field(max_length=32, description="入场时间")
    end_time: str = Field(max_length=32, description="出场时间")
    parking_name: str = Field(max_length=32, description="停车场名称")
    charging_duration: int = Field(description="计费时长，单位为秒")
    device_id: str = Field(max_length=32, description="停车场设备ID")


class GetOrderPayer(BaseResponse):
    """查询订单返回的付款人信息.

    Attributes:
        open_id: 用户在AppID下的标识。协议字段为 openid。
    """

    open_id: str = Field(
        alias="openid", max_length=32, description="用户在AppID下的标识"
    )


class GetOrderPromotionDetail(BaseResponse):
    """订单享受的优惠明细.

    Attributes:
        coupon_id: 券ID。
        name: 优惠名称。
        scope: 优惠范围。
        type: 优惠类型。
        stock_id: 活动ID。
        amount: 优惠券面额。
        wechat_pay_contribute: 微信出资，单位为分。协议字段为 wechatpay_contribute。
        merchant_contribute: 商户出资，单位为分。
        other_contribute: 其他出资，单位为分。
        currency: 优惠币种。
    """

    coupon_id: str = Field(max_length=32, description="券ID")
    name: Optional[str] = Field(None, max_length=128, description="优惠名称")
    scope: Optional[str] = Field(None, max_length=32, description="优惠范围")
    type: Optional[str] = Field(None, max_length=16, description="优惠类型")
    stock_id: Optional[str] = Field(None, max_length=32, description="活动ID")
    amount: int = Field(description="优惠券面额")
    wechat_pay_contribute: Optional[int] = Field(
        None, alias="wechatpay_contribute", description="微信出资，单位为分"
    )
    merchant_contribute: Optional[int] = Field(None, description="商户出资，单位为分")
    other_contribute: Optional[int] = Field(None, description="其他出资，单位为分")
    currency: Optional[str] = Field(None, max_length=16, description="优惠币种")
