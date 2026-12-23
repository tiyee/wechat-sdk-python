"""微信支付交易的数据模型."""

from typing import Optional

from pydantic import Field, ValidationInfo, field_validator

from ....core.models import BaseRequest, BaseResponse
from ....core.models import EmptyResponse as EmptyResponse


class GetOrderParams(BaseRequest):
    """按微信支付订单号或商户订单号查询普通支付订单的查询参数.

    Attributes:
        mch_id: 商户号。协议字段为 mchid。
    """

    mch_id: str = Field(
        alias="mchid", max_length=32, min_length=1, description="商户号"
    )


class GetOrderPayer(BaseResponse):
    """支付者信息.

    Attributes:
        open_id: 用户标识。协议字段为 openid。
    """

    open_id: Optional[str] = Field(
        None, alias="openid", max_length=128, description="用户标识"
    )


class GetOrderAmount(BaseResponse):
    """订单金额的字段.

    Attributes:
        total: 总金额，单位为分。
        payer_total: 用户支付金额，单位为分。
        currency: 货币类型。
        payer_currency: 用户支付币种。
    """

    total: Optional[int] = Field(None, ge=0, description="总金额，单位为分")
    payer_total: Optional[int] = Field(None, ge=0, description="用户支付金额，单位为分")
    currency: Optional[str] = Field(None, max_length=16, description="货币类型")
    payer_currency: Optional[str] = Field(
        None, max_length=16, description="用户支付币种"
    )


class GetOrderSceneInfo(BaseResponse):
    """场景信息.

    Attributes:
        device_id: 商户端设备号。
    """

    device_id: Optional[str] = Field(
        None, max_length=32, validate_default=True, description="商户端设备号"
    )

    @field_validator("device_id")
    @classmethod
    def _check_device_id(
        cls, value: Optional[str], info: ValidationInfo
    ) -> Optional[str]:
        """校验交易场景中的设备标识.

        Args:
            value (Optional[str]): 交易场景中的设备标识。
            info (ValidationInfo): Pydantic 提供的字段校验上下文。

        Returns:
            Optional[str]: 校验后的设备标识。
        """
        if value is None and not (info.context or {}).get("allow_missing_device_id"):
            raise ValueError("This order lookup requires scene_info.device_id")
        return value


class GetOrderPromotionDetailGoodsDetail(BaseResponse):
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


class GetOrderPromotionDetail(BaseResponse):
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
    """按微信支付订单号或商户订单号查询普通支付订单的响应数据.

    Attributes:
        app_id: 公众账号ID。协议字段为 appid。
        mch_id: 商户号。协议字段为 mchid。
        out_trade_no: 商户订单号。
        transaction_id: 微信支付订单号。
        trade_type: 交易类型。
        trade_state: 交易状态。
        trade_state_desc: 交易状态描述。
        bank_type: 银行类型。
        attach: 商户数据包。
        success_time: 支付完成时间。
        payer: 支付者信息。
        amount: 订单金额。
        scene_info: 场景信息。
        promotion_detail: 优惠功能。
    """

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
    """按商户订单号关闭尚未支付的普通支付订单的请求参数.

    Attributes:
        mch_id: 调用账号的商户号。协议字段为 mchid。
    """

    mch_id: str = Field(alias="mchid", description="调用账号的商户号")
