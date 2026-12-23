"""微信支付医保支付退款的数据模型."""

from pydantic import Field

from ....core.models import BaseRequest
from ....core.models import EmptyResponse as EmptyResponse


class NotifyRefundParams(BaseRequest):
    """向微信医保上报混合订单的医保退款结果的查询参数.

    Attributes:
        mix_trade_no: 医保自费混合订单号。
    """

    mix_trade_no: str = Field(
        max_length=32, min_length=1, description="医保自费混合订单号"
    )


class NotifyRefundBody(BaseRequest):
    """向微信医保上报混合订单的医保退款结果的请求体.

    Attributes:
        med_refund_total_fee: 医保退款总金额，单位为分。
        med_refund_gov_fee: 医保统筹退款金额，单位为分。
        med_refund_self_fee: 医保个账退款金额，单位为分。
        med_refund_other_fee: 医保其他退款金额，单位为分。
        refund_time: 医保退款成功时间。
        out_refund_no: 医疗机构退款单号。
    """

    med_refund_total_fee: int = Field(description="医保退款总金额，单位为分")
    med_refund_gov_fee: int = Field(description="医保统筹退款金额，单位为分")
    med_refund_self_fee: int = Field(description="医保个账退款金额，单位为分")
    med_refund_other_fee: int = Field(description="医保其他退款金额，单位为分")
    refund_time: str = Field(description="医保退款成功时间")
    out_refund_no: str = Field(description="医疗机构退款单号")
