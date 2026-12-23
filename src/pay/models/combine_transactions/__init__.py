"""微信支付合单支付的数据模型."""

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
    """商品单信息条目.

    Attributes:
        mchid: 商品单商户号。
        out_trade_no: 商品单商户订单号。
    """

    mchid: Optional[str]
    out_trade_no: Optional[str]


class GetOrderCombinePayerInfo(BaseResponse):
    """合单支付者信息.

    Attributes:
        open_id: 用户标识。协议字段为 openid。
    """

    open_id: Optional[str] = Field(None, alias="openid", description="用户标识")


class GetOrderSubOrdersAmount(BaseResponse):
    """商品单金额信息.

    Attributes:
        total_amount: 标价金额，单位为分。
        payer_amount: 用户支付金额，单位为分。
        currency: 标价币种。
        payer_currency: 用户支付币种。
        settlement_rate: 结算汇率。
    """

    total_amount: int = Field(description="标价金额，单位为分")
    payer_amount: int = Field(description="用户支付金额，单位为分")
    currency: str = Field(description="标价币种")
    payer_currency: Optional[str] = Field(None, description="用户支付币种")
    settlement_rate: Optional[int] = Field(None, description="结算汇率")


class GetOrderSubOrdersPromotionDetailGoodsDetail(BaseResponse):
    """单品条目.

    Attributes:
        goods_id: 商品编码。
        quantity: 商品数量。
        unit_price: 商品单价，单位为分。
        discount_amount: 商品优惠金额。
        goods_remark: 商品备注。
    """

    goods_id: str = Field(max_length=32, description="商品编码")
    quantity: int = Field(description="商品数量")
    unit_price: int = Field(ge=0, description="商品单价，单位为分")
    discount_amount: int = Field(ge=0, description="商品优惠金额")
    goods_remark: Optional[str] = Field(None, max_length=128, description="商品备注")


class GetOrderSubOrdersPromotionDetail(BaseResponse):
    """优惠功能条目.

    Attributes:
        coupon_id: 券ID。
        name: 优惠名称。
        scope: 优惠范围。
        type: 优惠类型。
        amount: 优惠券面额。
        stock_id: 活动ID。
        wechat_pay_contribute: 微信出资。协议字段为 wechatpay_contribute。
        merchant_contribute: 商户出资。
        other_contribute: 其他出资。
        currency: 优惠币种。
        goods_detail: 单品列表。
    """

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
    """商品单信息条目.

    Attributes:
        mch_id: 商品单商户号。协议字段为 mchid。
        trade_type: 交易类型。
        trade_state: 交易状态。
        bank_type: 银行类型。
        attach: 商户数据包。
        success_time: 支付完成时间。
        amount: 商品单金额信息。
        transaction_id: 商品单微信支付订单号。
        out_trade_no: 商品单商户订单号。
        promotion_detail: 优惠功能。
    """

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
    """场景信息.

    Attributes:
        device_id: 商户端设备号。
    """

    device_id: Optional[str] = Field(None, description="商户端设备号")


class GetOrderResponse(BaseResponse):
    """查询合单订单的响应数据.

    Attributes:
        combine_app_id: 合单商户公众账号ID。协议字段为 combine_appid。
        combine_mch_id: 合单商户号。协议字段为 combine_mchid。
        combine_payer_info: 合单支付者信息。
        sub_orders: 商品单信息列表。
        scene_info: 场景信息。
        combine_out_trade_no: 合单商户订单号。
    """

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
    """关闭合单订单的请求参数.

    Attributes:
        combine_app_id: 合单应用标识。协议字段为 combine_appid。
        sub_orders: 商品单信息。
    """

    combine_app_id: str = Field(alias="combine_appid", description="combine_appid")
    sub_orders: list[RequestObject[SubOrdersFields]] = Field(description="商品单信息。")
