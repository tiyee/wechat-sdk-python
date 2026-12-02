# Generated from src/work/api/external_contact/message.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.external_contact.message import SendBody, SendResponse


class MessageAPI(WorkAPI):
    async def send(self, **fields: Unpack[SendBody]) -> SendResponse:
        """接口英文名：send

        该接口用于发送「学校通知」。

        :param fields: 消息参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SendBody]
        :returns: SendResponse 对象，保留微信返回的业务字段。
        :rtype: SendResponse

        https://developer.work.weixin.qq.com/document/path/91609
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/message/send",
            json=self._checked_body(SendBody, fields),
            result_processor=response_parser(SendResponse),
        )
