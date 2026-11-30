"""视频号响应解码。"""

from ..core.response_decoder import JSONResponseDecoder


class ResponseDecoder(JSONResponseDecoder):
    """支持 JSON和加密回包。"""

    def encrypted(self, response):
        """使用当前账号的密钥验签并解密回包。"""
        return self.client.decrypt_response(response)
