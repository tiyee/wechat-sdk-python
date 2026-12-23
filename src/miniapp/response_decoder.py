"""小程序响应解码."""

from ..core.response_decoder import JSONResponseDecoder, decode_media
from .exceptions import MiniAppSystemError


class ResponseDecoder(JSONResponseDecoder):
    """支持 JSON 和素材文件."""

    @staticmethod
    def media(response):
        """读取素材文件，同时识别微信返回的 JSON 消息.

        Args:
            response: 原始 HTTP 响应。

        Returns:
            素材字节、下载对象或结构化响应。
        """
        return decode_media(MiniAppSystemError, response)
