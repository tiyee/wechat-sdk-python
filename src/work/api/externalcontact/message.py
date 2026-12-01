from wechat_sdk.core.models import JSONValue
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.externalcontact.message import SendResponse


class MessageAPI(WorkAPI):
    def send(self, **fields: JSONValue) -> SendResponse:
        """接口英文名：send

        该接口用于发送「学校通知」。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: SendResponse 对象，保留微信返回的业务字段。
        :rtype: SendResponse

        https://developer.work.weixin.qq.com/document/path/91609
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/message/send",
            json=fields,
            result_processor=response_parser(SendResponse),
        )
