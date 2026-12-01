from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseResponse


class GetOrderParkingInfo(BaseResponse):
    parking_id: str = Field(max_length=32, description="入场ID")
    plate_number: str = Field(max_length=32, description="车牌号")
    plate_color: str = Field(description="车牌颜色")
    start_time: str = Field(max_length=32, description="入场时间")
    end_time: str = Field(max_length=32, description="出场时间")
    parking_name: str = Field(max_length=32, description="停车场名称")
    charging_duration: int = Field(description="计费时长，单位为秒")
    device_id: str = Field(max_length=32, description="停车场设备ID")


class GetOrderPayer(BaseResponse):
    open_id: str = Field(
        alias="openid", max_length=32, description="用户在AppID下的标识"
    )


class GetOrderPromotionDetail(BaseResponse):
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
