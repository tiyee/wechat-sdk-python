# Generated from src/work/api/meeting/waiting_room.py by tools/generate_aio_api.py.
"""企业微信会议等候室接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ...models.meeting.waiting_room import (
    GetCurrentUserListBody,
    GetCurrentUserListResponse,
    GetUserListBody,
    GetUserListResponse,
)
from .. import WorkAPI


class WaitingRoomAPI(WorkAPI):
    """企业微信会议等候室接口."""

    async def get_current_user_list(
        self, **fields: Unpack[GetCurrentUserListBody]
    ) -> GetCurrentUserListResponse:
        """接口英文名：get_current_user_list.

        该接口用于获取实时等候室成员列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[GetCurrentUserListBody]): 必填参数为 meeting_id。按 GetCurrentUserListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetCurrentUserListResponse: 包含 has_more、next_cursor、user_list。

        Notes:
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
        """接口英文名：get_user_list.

        该接口用于获取等候室成员记录。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[GetUserListBody]): 必填参数为 meeting_id。按 GetUserListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetUserListResponse: 包含 has_more、next_cursor、user_list。

        Notes:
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
