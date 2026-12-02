# Generated from src/work/api/we_doc/smart_sheet/group_chat.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.we_doc.smart_sheet.group_chat import (
    GetBody,
    GetResponse,
    ListBody,
    ListResponse,
    UpdateBody,
)


class GroupChatAPI(WorkAPI):
    async def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get

        该接口用于获取群聊会话。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetBody]
        代开发应用、第三方应用暂不支持此接口。

        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/101028
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/groupchat/get",
            json=self._checked_body(GetBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetResponse),
        )

    async def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list

        该接口用于获取群聊列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListBody]
        代开发应用、第三方应用暂不支持此接口。

        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/100989
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/groupchat/list",
            json=self._checked_body(ListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListResponse),
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update

        该接口用于修改群聊会话。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateBody]
        代开发应用、第三方应用暂不支持此接口。

        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/101029
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/groupchat/update",
            json=self._checked_body(UpdateBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )


GroupchatAPI = GroupChatAPI
