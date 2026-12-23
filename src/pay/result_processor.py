"""微信支付 V3 结果转换."""

from ..core.responses import response_parser
from ..core.result_processor import ResultProcessor as BaseResultProcessor
from .models.notifications import PaymentNotification


class ResultProcessor(BaseResultProcessor):
    """微信支付的业务结果转换器.

    Attributes:
        payment_notification: 支付通知的解析配置。
    """

    payment_notification = staticmethod(response_parser(PaymentNotification))
