# Generated from src/work/api/message.py by tools/generate_aio_api.py.
from typing import Optional

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ..models.message import (
    RecallBody,
    SendBody,
    SendResponse,
    UpdateTemplateCardBody,
    UpdateTemplateCardResponse,
)
from ..models.query import MessageDebugParams
from . import WorkAPI


class MessageAPI(WorkAPI):
    async def recall(self, **fields: Unpack[RecallBody]) -> StatusResponse:
        """接口英文名：recall

        该接口用于撤回应用消息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[RecallBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/94867
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/message/recall",
            json=self._checked_body(RecallBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def send(
        self, *, debug: Optional[int] = None, **fields: Unpack[SendBody]
    ) -> SendResponse:
        """接口英文名：send

        该接口用于向指定成员、部门或标签发送应用消息。

        :param debug: 传 1 开启接口调试，可从错误响应获取额外的排查信息。
        :type debug: Optional[int]
        :param fields: 消息参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SendBody]
        :returns: SendResponse 对象，保留微信返回的业务字段。
        :rtype: SendResponse

        https://developer.work.weixin.qq.com/document/path/90236
        """
        message_type = fields.get("msg_type", fields.get("msgtype"))
        recipients = ("to_user", "to_party", "to_tag")
        payload = self._checked_body(
            SendBody,
            fields,
            required=(message_type,) if isinstance(message_type, str) else (),
            any_of=recipients,
        )
        return await self._arequest(
            "POST",
            "/cgi-bin/message/send",
            params=MessageDebugParams(debug=debug).to_payload(),
            json=payload,
            result_processor=response_parser(SendResponse),
        )

    async def update_template_card(
        self, **fields: Unpack[UpdateTemplateCardBody]
    ) -> UpdateTemplateCardResponse:
        """接口英文名：update_template_card

        该接口用于更新模版卡片消息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateTemplateCardBody]
        :returns: UpdateTemplateCardResponse 对象，保留微信返回的业务字段。
        :rtype: UpdateTemplateCardResponse

        https://developer.work.weixin.qq.com/document/path/94888
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/message/update_template_card",
            json=self._checked_body(
                UpdateTemplateCardBody, fields, any_of=("button", "template_card")
            ),
            result_processor=response_parser(UpdateTemplateCardResponse),
        )
