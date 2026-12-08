"""小程序二维码结果转换。"""

import base64

from ..core.result_processor import ResultProcessor as BaseResultProcessor


class ResultProcessor(BaseResultProcessor):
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
        raise self.system_error("Expected a WeChat QR code image")
