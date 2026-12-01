from pydantic import Field

from wechat_sdk.core.models import BaseResponse


class EmployeePaymentResponse(BaseResponse):
    partner_trade_no: str = Field(description="商户订单号")
    payment_no: str = Field(description="微信付款单号")
    payment_time: str = Field(description="付款成功时间")


class EmployeePaymentQueryResponse(BaseResponse):
    partner_trade_no: str = Field(description="商户订单号")
    detail_id: str = Field(description="微信付款单号")
    status: str = Field(description="员工付款状态")
