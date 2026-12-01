"""小程序结果处理：标准错误码、配送及营销等接口的专用错误码，默认返回完整结果。"""

import base64

from ..core.result_processor import AccountResultProcessor, check_error_code


class ResultProcessor(AccountResultProcessor):
    def qr_image(self, data: object) -> bytes:
        """保留二维码图片，或提取已验签、解密的 JSON 响应中的图片字段。"""
        if isinstance(data, bytes):
            return data
        if isinstance(data, dict) and isinstance(data.get("buffer"), str):
            try:
                image = base64.b64decode(data["buffer"], validate=True)
            except ValueError:
                image = b""
            if image.startswith((b"\x89PNG\r\n\x1a\n", b"\xff\xd8\xff")):
                return image
        raise self.client.system_error("Expected a WeChat QR code image")

    def check_error(self, path, data, status, *, managed_token=None):
        super().check_error(path, data, status, managed_token=managed_token)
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
            message = data.get("errmsg") or data.get("message", "")
            for field in ("ret", "code"):
                check_error_code(self.client, data.get(field, 0), message, status)
