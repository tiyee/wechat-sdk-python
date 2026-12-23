"""微信支付 V2 客户端的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseResponse


class DecryptRefundNotificationResponse(BaseResponse):
    """支付 V2 退款通知的解密结果.

    Attributes:
        transaction_id: 微信订单号。
        out_trade_no: 商户订单号。
        refund_id: 微信退款单号。
        out_refund_no: 商户退款单号。
        total_fee: 订单金额。
        settlement_total_fee: 应结订单金额。
        refund_fee: 申请退款金额。
        settlement_refund_fee: 退款金额。
        refund_status: 退款状态。
        success_time: 退款成功时间。
        refund_recv_account: 退款入账账户。协议字段为 refund_recv_accout。
        refund_account: 退款资金来源。
        refund_request_source: 退款发起来源。
        cash_refund_fee: 用户退款金额。
    """

    transaction_id: str = Field(description="微信订单号")
    out_trade_no: str = Field(description="商户订单号")
    refund_id: str = Field(description="微信退款单号")
    out_refund_no: str = Field(description="商户退款单号")
    total_fee: str = Field(description="订单金额")
    settlement_total_fee: Optional[str] = Field(None, description="应结订单金额")
    refund_fee: str = Field(description="申请退款金额")
    settlement_refund_fee: str = Field(description="退款金额")
    refund_status: str = Field(description="退款状态")
    success_time: Optional[str] = Field(None, description="退款成功时间")
    refund_recv_account: str = Field(
        alias="refund_recv_accout", description="退款入账账户"
    )
    refund_account: str = Field(description="退款资金来源")
    refund_request_source: str = Field(description="退款发起来源")
    cash_refund_fee: str = Field(description="用户退款金额")
