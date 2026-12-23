"""微信支付境内退款的数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field, with_config
from typing_extensions import Required, TypedDict

from .....core.models import (
    REQUEST_FIELDS_CONFIG,
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
    max_utf8_bytes,
)


class FromFields(RequestFields, total=False):
    """退款出资账户及金额.

    Attributes:
        account: 账号。
        amount: 金额。
    """

    account: Required[Literal["AVAILABLE", "UNAVAILABLE"]]
    amount: Required[int]


AmountFields = TypedDict(
    "AmountFields",
    {
        "refund": Required[int],
        "from": Optional[list[FromFields]],
        "total": Required[int],
        "currency": Required[Literal["CNY"]],
    },
    total=False,
)
with_config(REQUEST_FIELDS_CONFIG)(AmountFields)


class GoodsDetailFields(RequestFields, total=False):
    """退款商品条目.

    Attributes:
        merchant_goods_id: 商户侧商品 ID，最大长度为 32。
        wechatpay_goods_id: 微信支付商品 ID。
        goods_name: 商品名称。
        unit_price: 商品单价。
        refund_amount: 商品退款金额。
        refund_quantity: 商品退货数量。
    """

    merchant_goods_id: Required[Annotated[str, Field(max_length=32)]]
    wechatpay_goods_id: Optional[str]
    goods_name: Optional[str]
    unit_price: Required[int]
    refund_amount: Required[int]
    refund_quantity: Required[int]


class CreateRefundAmountFrom(BaseResponse):
    """退款出资账户及金额条目.

    Attributes:
        account: 出资账户类型。
        amount: 出资金额，单位为分。
    """

    account: str = Field(description="出资账户类型")
    amount: int = Field(description="出资金额，单位为分")


class CreateRefundAmount(BaseResponse):
    """金额信息.

    Attributes:
        total: 订单金额，单位为分。
        refund: 退款金额，单位为分。
        from_: 退款出资账户及金额。协议字段为 from。
        payer_total: 用户实际支付金额，单位为分。
        payer_refund: 用户退款金额，单位为分。
        settlement_refund: 应结退款金额，单位为分。
        settlement_total: 应结订单金额。
        discount_refund: 优惠退款金额，单位为分。
        currency: 退款币种。
        refund_fee: 手续费退款金额，单位为分。
    """

    total: int = Field(ge=0, description="订单金额，单位为分")
    refund: int = Field(description="退款金额，单位为分")
    from_: Optional[list[CreateRefundAmountFrom]] = Field(
        None, alias="from", description="退款出资账户及金额"
    )
    payer_total: int = Field(ge=0, description="用户实际支付金额，单位为分")
    payer_refund: int = Field(ge=0, description="用户退款金额，单位为分")
    settlement_refund: int = Field(ge=0, description="应结退款金额，单位为分")
    settlement_total: int = Field(description="应结订单金额")
    discount_refund: int = Field(description="优惠退款金额，单位为分")
    currency: str = Field(max_length=16, description="退款币种")
    refund_fee: Optional[int] = Field(None, description="手续费退款金额，单位为分")


class CreateRefundPromotionDetailGoodsDetail(BaseResponse):
    """退款商品条目.

    Attributes:
        merchant_goods_id: 商户侧商品编码。
        wechat_pay_goods_id: 微信侧商品编码。协议字段为 wechatpay_goods_id。
        goods_name: 商品名称。
        unit_price: 商品单价。
        refund_amount: 商品退款金额。
        refund_quantity: 商品退货数量。
    """

    merchant_goods_id: str = Field(max_length=32, description="商户侧商品编码")
    wechat_pay_goods_id: Optional[str] = Field(
        None, alias="wechatpay_goods_id", max_length=32, description="微信侧商品编码"
    )
    goods_name: Optional[str] = Field(None, max_length=256, description="商品名称")
    unit_price: int = Field(ge=0, description="商品单价")
    refund_amount: int = Field(description="商品退款金额")
    refund_quantity: int = Field(description="商品退货数量")


class CreateRefundPromotionDetail(BaseResponse):
    """优惠退款详情条目.

    Attributes:
        promotion_id: 券ID。
        scope: 优惠范围。
        type: 优惠类型。
        amount: 代金券面额。
        refund_amount: 优惠退款金额。
        goods_detail: 退款商品。
    """

    promotion_id: str = Field(max_length=32, description="券ID")
    scope: str = Field(description="优惠范围")
    type: str = Field(description="优惠类型")
    amount: int = Field(description="代金券面额")
    refund_amount: int = Field(description="优惠退款金额")
    goods_detail: Optional[list[CreateRefundPromotionDetailGoodsDetail]] = Field(
        None, description="退款商品"
    )


class _RefundResponse(BaseResponse):
    """退款结果的公共字段.

    Attributes:
        refund_id: 微信支付退款单号。
        out_refund_no: 商户退款单号。
        transaction_id: 微信支付订单号。
        out_trade_no: 商户订单号。
        channel: 退款渠道。
        user_received_account: 退款入账账户。
        success_time: 退款成功时间。
        create_time: 退款创建时间。
        status: 退款状态。
        funds_account: 资金账户。
        amount: 金额信息。
        promotion_detail: 优惠退款详情。
    """

    refund_id: str = Field(max_length=32, description="微信支付退款单号")
    out_refund_no: str = Field(max_length=64, description="商户退款单号")
    transaction_id: str = Field(max_length=32, description="微信支付订单号")
    out_trade_no: str = Field(max_length=32, description="商户订单号")
    channel: str = Field(description="退款渠道")
    user_received_account: str = Field(max_length=64, description="退款入账账户")
    success_time: Optional[str] = Field(None, max_length=64, description="退款成功时间")
    create_time: str = Field(max_length=64, description="退款创建时间")
    status: str = Field(description="退款状态")
    funds_account: str = Field(description="资金账户")
    amount: CreateRefundAmount = Field(description="金额信息")
    promotion_detail: Optional[list[CreateRefundPromotionDetail]] = Field(
        None, description="优惠退款详情"
    )


class CreateRefundResponse(_RefundResponse):
    """申请退款后返回的退款记录."""


class GetRefundResponse(_RefundResponse):
    """查询得到的退款记录."""


class ApplyAbnormalRefundResponse(_RefundResponse):
    """处理异常退款后返回的退款记录."""


class CreateRefundRequest(BaseRequest):
    """申请退款的请求参数.

    Attributes:
        transaction_id: 微信支付订单号，与 out_trade_no 二选一。
        out_trade_no: 商户订单号，与 transaction_id 二选一。
        out_refund_no: 商户退款单号。
        reason: 退款原因，最多 80 字节。订单金额不超过 1 元且为部分退款时，用户的退款通知中不展示原因。
        notify_url: 退款结果回调url。
        funds_account: 退款资金来源。
        amount: 退款金额对象。refund、total 和 currency 必填。人民币金额以分为单位，currency 填 "CNY"。
        goods_detail: 退款商品。
    """

    transaction_id: Optional[str] = Field(
        None, description="微信支付订单号，与 out_trade_no 二选一。"
    )
    out_trade_no: Optional[str] = Field(
        None, description="商户订单号，与 transaction_id 二选一。"
    )
    out_refund_no: str = Field(description="商户退款单号。")
    reason: Optional[Annotated[str, max_utf8_bytes(80)]] = Field(
        None,
        description="退款原因，最多 80 字节。订单金额不超过 1 元且为部分退款时，用户的退款通知中不展示原因。",
    )
    notify_url: Optional[str] = Field(None, description="退款结果回调url。")
    funds_account: Optional[str] = Field(None, description="退款资金来源。")
    amount: RequestObject[AmountFields] = Field(
        description='退款金额对象。refund、total 和 currency 必填。人民币金额以分为单位，currency 填 "CNY"。'
    )
    goods_detail: Optional[list[RequestObject[GoodsDetailFields]]] = Field(
        None, description="退款商品。"
    )


class ApplyAbnormalRefundRequest(BaseRequest):
    """发起异常退款的请求参数.

    Attributes:
        out_refund_no: 商户退款单号。
        type: 异常退款处理方式。
        bank_type: 开户银行。
        bank_account: 收款银行卡号。
        real_name: 收款用户姓名。
    """

    out_refund_no: str = Field(description="商户退款单号。")
    type: str = Field(description="异常退款处理方式。")
    bank_type: Optional[str] = Field(None, description="开户银行。")
    bank_account: Optional[str] = Field(None, description="收款银行卡号。")
    real_name: Optional[str] = Field(None, description="收款用户姓名。")
