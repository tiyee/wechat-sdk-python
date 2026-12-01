from typing import Optional

from pydantic import Field, ValidationInfo, field_validator

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import EmptyResponse as EmptyResponse


class GetOrderParams(BaseRequest):
    mch_id: str = Field(
        alias="mchid", max_length=32, min_length=1, description="商户号"
    )


class GetOrderPayer(BaseResponse):
    open_id: Optional[str] = Field(
        None, alias="openid", max_length=128, description="用户标识"
    )


class GetOrderAmount(BaseResponse):
    total: Optional[int] = Field(None, ge=0, description="总金额，单位为分")
    payer_total: Optional[int] = Field(None, ge=0, description="用户支付金额，单位为分")
    currency: Optional[str] = Field(None, max_length=16, description="货币类型")
    payer_currency: Optional[str] = Field(
        None, max_length=16, description="用户支付币种"
    )


class GetOrderSceneInfo(BaseResponse):
    device_id: Optional[str] = Field(
        None, max_length=32, validate_default=True, description="商户端设备号"
    )

    @field_validator("device_id")
    @classmethod
    def _check_device_id(
        cls, value: Optional[str], info: ValidationInfo
    ) -> Optional[str]:
        if value is None and not (info.context or {}).get("allow_missing_device_id"):
            raise ValueError("This order lookup requires scene_info.device_id")
        return value


class GetOrderPromotionDetailGoodsDetail(BaseResponse):
    goods_id: str = Field(max_length=32, description="商品编码")
    quantity: int = Field(description="商品数量")
    unit_price: int = Field(ge=0, description="商品单价，单位为分")
    discount_amount: int = Field(ge=0, description="商品优惠金额")
    goods_remark: Optional[str] = Field(None, max_length=128, description="商品备注")


class GetOrderPromotionDetail(BaseResponse):
    coupon_id: str = Field(max_length=32, description="券ID")
    name: str = Field(max_length=64, description="优惠名称")
    scope: Optional[str] = Field(None, max_length=32, description="优惠范围")
    type: Optional[str] = Field(None, max_length=32, description="优惠类型")
    amount: int = Field(description="优惠券面额")
    stock_id: Optional[str] = Field(None, max_length=32, description="活动ID")
    wechat_pay_contribute: Optional[int] = Field(
        None, alias="wechatpay_contribute", description="微信出资"
    )
    merchant_contribute: Optional[int] = Field(None, description="商户出资")
    other_contribute: Optional[int] = Field(None, description="其他出资")
    currency: Optional[str] = Field(None, max_length=16, description="优惠币种")
    goods_detail: Optional[list[GetOrderPromotionDetailGoodsDetail]] = Field(
        None, description="单品列表"
    )


class GetOrderResponse(BaseResponse):
    app_id: str = Field(alias="appid", max_length=32, description="公众账号ID")
    mch_id: str = Field(alias="mchid", max_length=32, description="商户号")
    out_trade_no: str = Field(max_length=32, description="商户订单号")
    transaction_id: Optional[str] = Field(
        None, max_length=32, description="微信支付订单号"
    )
    trade_type: Optional[str] = Field(None, max_length=16, description="交易类型")
    trade_state: str = Field(max_length=32, description="交易状态")
    trade_state_desc: str = Field(max_length=256, description="交易状态描述")
    bank_type: Optional[str] = Field(None, max_length=32, description="银行类型")
    attach: Optional[str] = Field(None, max_length=128, description="商户数据包")
    success_time: Optional[str] = Field(None, max_length=64, description="支付完成时间")
    payer: Optional[GetOrderPayer] = Field(None, description="支付者信息")
    amount: Optional[GetOrderAmount] = Field(None, description="订单金额")
    scene_info: Optional[GetOrderSceneInfo] = Field(None, description="场景信息")
    promotion_detail: Optional[list[GetOrderPromotionDetail]] = Field(
        None, description="优惠功能"
    )


class CloseOrderRequest(BaseRequest):
    mch_id: str = Field(alias="mchid", description="调用账号的商户号")
