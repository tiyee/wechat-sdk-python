from typing import Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
)
from ....core.models import EmptyResponse as EmptyResponse


class SubOrdersFields(RequestFields, total=False):
    mchid: Optional[str]
    out_trade_no: Optional[str]


class GetOrderCombinePayerInfo(BaseResponse):
    open_id: Optional[str] = Field(None, alias="openid", description="用户标识")


class GetOrderSubOrdersAmount(BaseResponse):
    total_amount: int = Field(description="标价金额，单位为分")
    payer_amount: int = Field(description="用户支付金额，单位为分")
    currency: str = Field(description="标价币种")
    payer_currency: Optional[str] = Field(None, description="用户支付币种")
    settlement_rate: Optional[int] = Field(None, description="结算汇率")


class GetOrderSubOrdersPromotionDetailGoodsDetail(BaseResponse):
    goods_id: str = Field(max_length=32, description="商品编码")
    quantity: int = Field(description="商品数量")
    unit_price: int = Field(ge=0, description="商品单价，单位为分")
    discount_amount: int = Field(ge=0, description="商品优惠金额")
    goods_remark: Optional[str] = Field(None, max_length=128, description="商品备注")


class GetOrderSubOrdersPromotionDetail(BaseResponse):
    coupon_id: str = Field(max_length=32, description="券ID")
    name: Optional[str] = Field(None, max_length=64, description="优惠名称")
    scope: Optional[str] = Field(None, max_length=32, description="优惠范围")
    type: Optional[str] = Field(None, description="优惠类型")
    amount: int = Field(description="优惠券面额")
    stock_id: Optional[str] = Field(None, max_length=32, description="活动ID")
    wechat_pay_contribute: Optional[int] = Field(
        None, alias="wechatpay_contribute", description="微信出资"
    )
    merchant_contribute: Optional[int] = Field(None, description="商户出资")
    other_contribute: Optional[int] = Field(None, description="其他出资")
    currency: Optional[str] = Field(None, description="优惠币种")
    goods_detail: Optional[list[GetOrderSubOrdersPromotionDetailGoodsDetail]] = Field(
        None, description="单品列表"
    )


class GetOrderSubOrders(BaseResponse):
    mch_id: str = Field(alias="mchid", description="商品单商户号")
    trade_type: Optional[str] = Field(None, description="交易类型")
    trade_state: str = Field(description="交易状态")
    bank_type: Optional[str] = Field(None, description="银行类型")
    attach: Optional[str] = Field(None, max_length=128, description="商户数据包")
    success_time: Optional[str] = Field(None, description="支付完成时间")
    amount: Optional[GetOrderSubOrdersAmount] = Field(
        None, description="商品单金额信息"
    )
    transaction_id: Optional[str] = Field(None, description="商品单微信支付订单号")
    out_trade_no: str = Field(max_length=32, description="商品单商户订单号")
    promotion_detail: Optional[list[GetOrderSubOrdersPromotionDetail]] = Field(
        None, description="优惠功能"
    )


class GetOrderSceneInfo(BaseResponse):
    device_id: Optional[str] = Field(None, description="商户端设备号")


class GetOrderResponse(BaseResponse):
    combine_app_id: str = Field(alias="combine_appid", description="合单商户公众账号ID")
    combine_mch_id: str = Field(alias="combine_mchid", description="合单商户号")
    combine_payer_info: Optional[GetOrderCombinePayerInfo] = Field(
        None, description="合单支付者信息"
    )
    sub_orders: Optional[list[GetOrderSubOrders]] = Field(
        None, description="商品单信息列表"
    )
    scene_info: Optional[GetOrderSceneInfo] = Field(None, description="场景信息")
    combine_out_trade_no: str = Field(description="合单商户订单号")


class CloseOrderRequest(BaseRequest):
    combine_app_id: str = Field(alias="combine_appid", description="combine_appid")
    sub_orders: list[RequestObject[SubOrdersFields]] = Field(description="商品单信息。")
