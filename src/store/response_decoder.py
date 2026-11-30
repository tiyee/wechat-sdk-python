"""微信小店响应解码。"""

from ..core.response_decoder import JSONResponseDecoder, decode_media


class ResponseDecoder(JSONResponseDecoder):
    """支持 JSON、素材文件和加密回包。"""

    def media(self, response):
        """读取素材文件，同时识别微信返回的 JSON 消息。"""
        return decode_media(self.client, response)

    def encrypted(self, response):
        """使用当前账号的密钥验签并解密回包。"""
        return self.client.decrypt_response(response)
