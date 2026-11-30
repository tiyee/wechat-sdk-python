from pydantic import Field

from wechat_sdk.core.models import BaseRequest
from wechat_sdk.core.models import EmptyResponse as EmptyResponse


class NotifyRefundParams(BaseRequest):
    mix_trade_no: str = Field(
        max_length=32, min_length=1, description="医保自费混合订单号"
    )


class NotifyRefundBody(BaseRequest):
    med_refund_total_fee: int = Field(description="医保退款总金额，单位为分")
    med_refund_gov_fee: int = Field(description="医保统筹退款金额，单位为分")
    med_refund_self_fee: int = Field(description="医保个账退款金额，单位为分")
    med_refund_other_fee: int = Field(description="医保其他退款金额，单位为分")
    refund_time: str = Field(description="医保退款成功时间")
    out_refund_no: str = Field(description="医疗机构退款单号")
