"""x402响应解码：预下单 JSON 对象。"""

from ...core.response_decoder import JSONResponseDecoder
from ..response_decoder import json_object
from .exceptions import X402SystemError


class ResponseDecoder(JSONResponseDecoder):
    @staticmethod
    def json(response):
        return json_object(response, X402SystemError)
