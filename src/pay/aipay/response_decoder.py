"""x402响应解码：预下单 JSON 对象。"""

from ...core.response_decoder import JSONResponseDecoder
from ..response_decoder import json_object


class ResponseDecoder(JSONResponseDecoder):
    def json(self, response):
        return json_object(response, self.client.system_error)
