"""Wire decoding for WeCom JSON and file responses."""

from ..core.response_decoder import JSONResponseDecoder
from .exceptions import WorkSystemError
from .models.media.media import MediaDownload


class ResponseDecoder(JSONResponseDecoder):
    """企业微信的HTTP响应解码器."""

    @staticmethod
    def download(response):
        """解码下载结果并识别接口错误.

        Args:
            response: 原始 HTTP 响应。

        Returns:
            下载的文件字节或结构化响应。
        """
        if not response.is_success:
            return response.json()
        content = response.content
        if not content:
            raise WorkSystemError("WeCom returned an empty download")
        # A temporary file can itself be text, JSON, or CSV. A JSON envelope
        # without a filename can instead be an error or a QR-code URL.
        disposition = response.headers.get("Content-Disposition", "")
        is_attachment = disposition.partition(";")[0].strip().lower() == "attachment"
        if response.status_code != 206 and not is_attachment:
            if content.removeprefix(b"\xef\xbb\xbf").lstrip().startswith(b"{"):
                try:
                    value = response.json()
                except ValueError:
                    pass
                else:
                    if isinstance(value, dict) and (
                        "errcode" in value or "qrcode" in value
                    ):
                        return value
        return content

    def media(self, response):
        """解码素材响应并识别结构化错误.

        Args:
            response: 原始 HTTP 响应。

        Returns:
            素材字节、下载对象或结构化响应。
        """
        data = self.download(response)
        if isinstance(data, bytes):
            return MediaDownload(data, response.status_code, response.headers)
        return data
