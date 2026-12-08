"""微信支付 V3 结果转换。"""

from ..core.responses import response_parser
from ..core.result_processor import ResultProcessor as BaseResultProcessor
from .models.notifications import PaymentNotification


class ResultProcessor(BaseResultProcessor):
    payment_notification = staticmethod(response_parser(PaymentNotification))
