from typing import Annotated, List, Optional

from pydantic import Field

from wechat_sdk.core.models import (
    BaseRequest,
    BaseResponse,
    JSONObject,
    JSONValue,
    max_utf8_bytes,
)


class CreateRefundAmountFrom(BaseResponse):
    account: str = Field(description="出资账户类型")
    amount: int = Field(description="出资金额，单位为分")


class CreateRefundAmount(BaseResponse):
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
    merchant_goods_id: str = Field(max_length=32, description="商户侧商品编码")
    wechat_pay_goods_id: Optional[str] = Field(
        None, alias="wechatpay_goods_id", max_length=32, description="微信侧商品编码"
    )
    goods_name: Optional[str] = Field(None, max_length=256, description="商品名称")
    unit_price: int = Field(ge=0, description="商品单价")
    refund_amount: int = Field(description="商品退款金额")
    refund_quantity: int = Field(description="商品退货数量")


class CreateRefundPromotionDetail(BaseResponse):
    promotion_id: str = Field(max_length=32, description="券ID")
    scope: str = Field(description="优惠范围")
    type: str = Field(description="优惠类型")
    amount: int = Field(description="代金券面额")
    refund_amount: int = Field(description="优惠退款金额")
    goods_detail: Optional[list[CreateRefundPromotionDetailGoodsDetail]] = Field(
        None, description="退款商品"
    )


class CreateRefundResponse(BaseResponse):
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


class GetRefundResponse(BaseResponse):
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


class ApplyAbnormalRefundResponse(BaseResponse):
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


class CreateRefundRequest(BaseRequest):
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
    amount: JSONObject = Field(
        description='退款金额对象。refund、total 和 currency 必填。人民币金额以分为单位，currency 填 "CNY"。'
    )
    goods_detail: Optional[List[JSONValue]] = Field(None, description="退款商品。")


class ApplyAbnormalRefundRequest(BaseRequest):
    out_refund_no: str = Field(description="商户退款单号。")
    type: str = Field(description="异常退款处理方式。")
    bank_type: Optional[str] = Field(None, description="开户银行。")
    bank_account: Optional[str] = Field(None, description="收款银行卡号。")
    real_name: Optional[str] = Field(None, description="收款用户姓名。")
