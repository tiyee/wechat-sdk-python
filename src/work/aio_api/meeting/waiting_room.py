# Generated from src/work/api/meeting/waiting_room.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.meeting.waiting_room import (
    GetCurrentUserListBody,
    GetCurrentUserListResponse,
    GetUserListBody,
    GetUserListResponse,
)


class WaitingRoomAPI(WorkAPI):
    async def get_current_user_list(
        self, **fields: Unpack[GetCurrentUserListBody]
    ) -> GetCurrentUserListResponse:
        """接口英文名：get_current_user_list

        该接口用于获取实时等候室成员列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetCurrentUserListBody]
        :returns: GetCurrentUserListResponse 对象，保留微信返回的业务字段。
        :rtype: GetCurrentUserListResponse

        https://developer.work.weixin.qq.com/document/path/98163
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/waitingroom/get_current_user_list",
            json=self._checked_body(GetCurrentUserListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetCurrentUserListResponse),
        )

    async def get_user_list(
        self, **fields: Unpack[GetUserListBody]
    ) -> GetUserListResponse:
        """接口英文名：get_user_list

        该接口用于获取等候室成员记录。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetUserListBody]
        :returns: GetUserListResponse 对象，保留微信返回的业务字段。
        :rtype: GetUserListResponse

        https://developer.work.weixin.qq.com/document/path/98164
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/waitingroom/get_user_list",
            json=self._checked_body(GetUserListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetUserListResponse),
        )


WaitingroomAPI = WaitingRoomAPI
