"""公众号响应解码."""

from ..core.response_decoder import JSONResponseDecoder, decode_media
from .exceptions import OfficialAccountSystemError


class ResponseDecoder(JSONResponseDecoder):
    """支持 JSON、素材文件和 CSV 账单."""

    @staticmethod
    def media(response):
        """读取素材文件，同时识别微信返回的 JSON 消息.

        Args:
            response: 原始 HTTP 响应。

        Returns:
            素材字节、下载对象或结构化响应。
        """
        return decode_media(OfficialAccountSystemError, response)

    @staticmethod
    def csv(response):
        """读取 CSV 账单，同时识别 JSON 错误.

        Args:
            response: 原始 HTTP 响应。

        Returns:
            报表原文或结构化响应。
        """
        return decode_media(OfficialAccountSystemError, response, allow_csv=True)
