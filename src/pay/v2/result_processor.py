"""微信支付 V2 结果转换。"""

from ...core.responses import response_parser
from ...core.result_processor import ResultProcessor as BaseResultProcessor
from .models.client import DecryptRefundNotificationResponse


class ResultProcessor(BaseResultProcessor):
    refund_notification = staticmethod(
        response_parser(DecryptRefundNotificationResponse)
    )
