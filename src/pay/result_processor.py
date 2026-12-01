"""微信支付 V3结果处理：检查 HTTP 状态和支付错误码，默认返回完整结果。"""

import httpx

from .._transport import raise_api_error, raise_http_error
from ..core.responses import response_parser
from ..core.result_processor import ResultProcessor as BaseResultProcessor
from .models.notifications import PaymentNotification

PAY_SYSTEM_CODES = ("SYSTEM_ERROR", "SYSTEMERROR", "INTERNAL_SERVER_ERROR")


class ResultProcessor(BaseResultProcessor):
    payment_notification = staticmethod(response_parser(PaymentNotification))

    def parse_response(self, response, response_decoder=None):
        self.check_status(response)
        decoder = (
            self.client.response_decoder.json
            if response_decoder is None
            else response_decoder
        )
        data = decoder(response)
        if isinstance(data, dict):
            self.check_errcode(data, response.status_code)
        return data

    def check_err_code(self, data, status):
        super().check_err_code(data, status)
        # Some endpoints report a payment error envelope even on HTTP success.
        if "code" in data and (
            not 200 <= status < 300
            or ("message" in data and data["code"] not in ("SUCCESS", "0", 0))
        ):
            raise_api_error(self.client, data["code"], data.get("message", ""), status)

    def check_status(self, response: httpx.Response) -> None:
        if response.is_success:
            return
        try:
            error = response.json()
        except ValueError:
            error = None
        if isinstance(error, dict):
            self.check_errcode(error, response.status_code)
        raise_http_error(self.client, response.status_code)
