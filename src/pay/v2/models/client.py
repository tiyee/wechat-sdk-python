from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseResponse


class DecryptRefundNotificationResponse(BaseResponse):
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
