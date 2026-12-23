"""Protocol checks shared by JSON payment clients.

Attributes:
    PAY_SYSTEM_CODES: 微信支付系统错误码集合。
"""

import httpx

from .._transport import ClientSession, raise_api_error, raise_http_error

PAY_SYSTEM_CODES = ("SYSTEM_ERROR", "SYSTEMERROR", "INTERNAL_SERVER_ERROR")


class PayJSONSession(ClientSession):
    """校验微信支付的HTTP状态并解码JSON响应."""

    def _parse_payment_response(self, response, response_decoder=None):
        """验证并解析支付响应.

        Args:
            response: 原始 HTTP 响应。
            response_decoder: 将 HTTP 响应解码为业务数据的函数。

        Returns:
            校验通过并解码后的支付数据。
        """
        self._check_status(response)
        decoder = (
            self.response_decoder.json if response_decoder is None else response_decoder
        )
        data = decoder(response)
        if isinstance(data, dict):
            self._check_errcode(data, response.status_code)
        return data

    def _check_errcode(self, data, status):
        """检查微信业务错误码并在失败时抛出异常.

        Args:
            data: 待处理的数据。
            status: HTTP 状态码。
        """
        super()._check_errcode(data, status)
        # Some endpoints report a payment error envelope even on HTTP success.
        if "code" in data and (
            not 200 <= status < 300
            or ("message" in data and data["code"] not in ("SUCCESS", "0", 0))
        ):
            raise_api_error(self, data["code"], data.get("message", ""), status)

    def _check_status(self, response: httpx.Response) -> None:
        """检查支付接口的 HTTP 状态码.

        Args:
            response (httpx.Response): 原始 HTTP 响应。
        """
        if response.is_success:
            return
        try:
            error = response.json()
        except ValueError:
            error = None
        if isinstance(error, dict):
            self._check_errcode(error, response.status_code)
        raise_http_error(self, response.status_code)
