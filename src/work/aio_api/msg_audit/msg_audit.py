# Generated from src/work/api/msg_audit/msg_audit.py by tools/generate_aio_api.py.
"""企业微信会话内容存档接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ..._field_names import wire_body
from ...models.msg_audit.msg_audit import (
    CheckRoomAgreeBody,
    CheckRoomAgreeResponse,
    CheckSingleAgreeBody,
    CheckSingleAgreeResponse,
    GetPermitUserListBody,
    GetPermitUserListResponse,
    GetRobotInfoResponse,
)
from ...models.query import RobotIdParams
from .. import WorkAPI


class MsgAuditAPI(WorkAPI):
    """企业微信会话内容存档接口."""

    async def check_room_agree(
        self, **fields: Unpack[CheckRoomAgreeBody]
    ) -> CheckRoomAgreeResponse:
        """接口英文名：check_room_agree.

        该接口用于查询群聊中外部成员的会话存档同意情况。

        Args:
            **fields (Unpack[CheckRoomAgreeBody]): 必填参数为 room_id。按 CheckRoomAgreeBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CheckRoomAgreeResponse: 包含 agree_info。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91782
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/msgaudit/check_room_agree",
            json=self._checked_body(CheckRoomAgreeBody, fields),
            result_processor=response_parser(CheckRoomAgreeResponse),
        )

    async def check_single_agree(
        self, **fields: Unpack[CheckSingleAgreeBody]
    ) -> CheckSingleAgreeResponse:
        """接口英文名：check_single_agree.

        该接口用于查询单聊中外部成员的会话存档同意情况。

        Args:
            **fields (Unpack[CheckSingleAgreeBody]): 必填参数为 info。按 CheckSingleAgreeBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CheckSingleAgreeResponse: 包含 agree_info。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91782
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/msgaudit/check_single_agree",
            json=self._checked_body(CheckSingleAgreeBody, fields),
            result_processor=response_parser(CheckSingleAgreeResponse),
        )

    async def get_permit_user_list(
        self, **fields: Unpack[GetPermitUserListBody]
    ) -> GetPermitUserListResponse:
        """接口英文名：get_permit_user_list.

        该接口用于获取会话内容存档开启成员列表。

        Args:
            **fields (Unpack[GetPermitUserListBody]): 按 GetPermitUserListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetPermitUserListResponse: 包含 ids。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91614
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/msgaudit/get_permit_user_list",
            json=wire_body(GetPermitUserListBody, fields),
            result_processor=response_parser(GetPermitUserListResponse),
        )

    async def get_robot_info(self, *, robot_id: str) -> GetRobotInfoResponse:
        """接口英文名：get_robot_info.

        该接口用于获取会话内容。

        Args:
            robot_id (str): 会话存档记录中要查询的机器人 ID。

        Returns:
            GetRobotInfoResponse: 包含 data。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91774
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/msgaudit/get_robot_info",
            params=RobotIdParams(robot_id=robot_id).to_payload(),
            result_processor=response_parser(GetRobotInfoResponse),
        )


MsgauditAPI = MsgAuditAPI
