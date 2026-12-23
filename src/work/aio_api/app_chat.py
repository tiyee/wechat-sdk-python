# Generated from src/work/api/app_chat.py by tools/generate_aio_api.py.
"""企业微信应用群聊接口."""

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
    """企业微信应用群聊接口."""

    async def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create.

        该接口用于创建群聊会话。

        Args:
            **fields (Unpack[CreateBody]): 必填参数为 user_list。按 CreateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CreateResponse: 包含 chat_id。

        Notes:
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
        """接口英文名：get.

        该接口用于获取群聊会话。

        Args:
            chat_id (str): 要查询的群聊 ID。

        Returns:
            GetResponse: 包含 chat_info。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98914
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/appchat/get",
            params=ChatIdParams(chat_id=chat_id).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    async def send(self, **fields: Unpack[SendBody]) -> StatusResponse:
        """接口英文名：send.

        该接口用于应用推送消息。

        Args:
            **fields (Unpack[SendBody]): 消息参数使用蛇形命名，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90248
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/appchat/send",
            json=self._checked_body(SendBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于修改群聊会话。

        Args:
            **fields (Unpack[UpdateBody]): 必填参数为 chat_id。按 UpdateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98913
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/appchat/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )


AppchatAPI = AppChatAPI
