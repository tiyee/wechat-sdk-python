"""Protocol checks shared by JSON payment clients."""

import httpx

from .._transport import ClientSession, raise_api_error, raise_http_error

PAY_SYSTEM_CODES = ("SYSTEM_ERROR", "SYSTEMERROR", "INTERNAL_SERVER_ERROR")


class PayJSONSession(ClientSession):
    def _parse_payment_response(self, response, response_decoder=None):
        self._check_status(response)
        decoder = (
            self.response_decoder.json if response_decoder is None else response_decoder
        )
        data = decoder(response)
        if isinstance(data, dict):
            self._check_errcode(data, response.status_code)
        return data

    def _check_errcode(self, data, status):
        super()._check_errcode(data, status)
        # Some endpoints report a payment error envelope even on HTTP success.
        if "code" in data and (
            not 200 <= status < 300
            or ("message" in data and data["code"] not in ("SUCCESS", "0", 0))
        ):
            raise_api_error(self, data["code"], data.get("message", ""), status)

    def _check_status(self, response: httpx.Response) -> None:
        if response.is_success:
            return
        try:
            error = response.json()
        except ValueError:
            error = None
        if isinstance(error, dict):
            self._check_errcode(error, response.status_code)
        raise_http_error(self, response.status_code)
