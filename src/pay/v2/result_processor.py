"""微信支付 V2 结果转换."""

from ...core.responses import response_parser
from ...core.result_processor import ResultProcessor as BaseResultProcessor
from .models.client import DecryptRefundNotificationResponse


class ResultProcessor(BaseResultProcessor):
    """微信支付的业务结果转换器.

    Attributes:
        refund_notification: 退款通知的解析配置。
    """

    refund_notification = staticmethod(
        response_parser(DecryptRefundNotificationResponse)
    )
