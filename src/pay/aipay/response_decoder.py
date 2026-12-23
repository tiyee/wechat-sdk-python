"""x402 响应解码：预下单 JSON 对象."""

from ...core.response_decoder import JSONResponseDecoder
from ..response_decoder import json_object
from .exceptions import X402SystemError


class ResponseDecoder(JSONResponseDecoder):
    """微信支付的HTTP响应解码器."""

    @staticmethod
    def json(response):
        """读取响应的 JSON 内容.

        Args:
            response: 原始 HTTP 响应。

        Returns:
            解码后的 JSON 对象。
        """
        return json_object(response, X402SystemError)
