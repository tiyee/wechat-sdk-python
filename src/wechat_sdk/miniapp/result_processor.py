"""小程序结果处理：标准错误码、配送及营销等接口的专用错误码，默认返回完整结果。"""

from ..core.result_processor import AccountResultProcessor, check_error_code


class ResultProcessor(AccountResultProcessor):
    def check_error(self, path, data, status):
        super().check_error(path, data, status)
        if path.startswith("/cgi-bin/express/local/"):
            check_error_code(
                self.client,
                data.get("resultcode", 0),
                data.get("resultmsg", ""),
                status,
            )
        elif path == "/cityservice/getmsgrelation":
            check_error_code(
                self.client, data.get("err_code", 0), data.get("err_msg", ""), status
            )
        elif path.startswith("/marketing/"):
            check_error_code(
                self.client,
                data.get("ret", data.get("code", 0)),
                data.get("errmsg") or data.get("message", ""),
                status,
            )
