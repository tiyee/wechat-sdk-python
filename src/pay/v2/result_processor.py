"""检查微信支付 V2 的返回状态和业务结果。"""

from ..._transport import raise_api_error, raise_http_error
from ...core.responses import response_parser
from ...core.result_processor import ResultProcessor as BaseResultProcessor
from .exceptions import PayV2SystemError
from .models.client import DecryptRefundNotificationResponse


class ResultProcessor(BaseResultProcessor):
    refund_notification = staticmethod(
        response_parser(DecryptRefundNotificationResponse)
    )

    def check_return_code(self, data, response):
        status = response.status_code
        if not data.get("return_code"):
            if not response.is_success:
                raise_http_error(self.client, status)
            raise PayV2SystemError(
                f"WeChat Pay V2 returned HTTP {status} without a return_code",
                status_code=status,
            )
        if data["return_code"] != "SUCCESS":
            raise_api_error(
                self.client,
                data.get("error_code") or data.get("err_code") or data["return_code"],
                data.get("return_msg", ""),
                status,
            )

    def check_result_code(self, data, status, *, require_result):
        if require_result and not data.get("result_code"):
            raise PayV2SystemError("Missing V2 result_code", status_code=status)
        if data.get("result_code", "SUCCESS") != "SUCCESS":
            raise_api_error(
                self.client,
                data.get("err_code", "FAIL"),
                data.get("err_code_des", ""),
                status,
            )
