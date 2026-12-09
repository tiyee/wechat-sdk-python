# Generated from src/work/api/app_chat.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ..models.app_chat import (
    CreateBody,
    CreateResponse,
    GetResponse,
    SendBody,
    UpdateBody,
)
from ..models.query import ChatIdParams
from . import WorkAPI


class AppChatAPI(WorkAPI):
    async def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create

        该接口用于创建群聊会话。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateBody]
        :returns: CreateResponse 对象，保留微信返回的业务字段。
        :rtype: CreateResponse

        https://developer.work.weixin.qq.com/document/path/90245
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/appchat/create",
            json=self._checked_body(CreateBody, fields),
            result_processor=response_parser(CreateResponse),
        )

    @renamed_keywords(chatid="chat_id")
    async def get(self, *, chat_id: str) -> GetResponse:
        """接口英文名：get

        该接口用于获取群聊会话。

        :param chat_id: 要查询的群聊 ID。
        :type chat_id: str
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/98914
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/appchat/get",
            params=ChatIdParams(chat_id=chat_id).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    async def send(self, **fields: Unpack[SendBody]) -> StatusResponse:
        """接口英文名：send

        该接口用于应用推送消息。

        :param fields: 消息参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SendBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90248
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/appchat/send",
            json=self._checked_body(SendBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update

        该接口用于修改群聊会话。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98913
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/appchat/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )


AppchatAPI = AppChatAPI
