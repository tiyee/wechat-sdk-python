# Generated from src/work/api/msg_audit/msg_audit.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.aio_api.msg_audit.group_chat import GroupChatAPI
from wechat_sdk.work.models.msg_audit.msg_audit import (
    CheckRoomAgreeBody,
    CheckRoomAgreeResponse,
    CheckSingleAgreeBody,
    CheckSingleAgreeResponse,
    GetPermitUserListBody,
    GetPermitUserListResponse,
    GetRobotInfoResponse,
)


class MsgAuditAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.group_chat = self.groupchat = GroupChatAPI(client)

    async def check_room_agree(
        self, **fields: Unpack[CheckRoomAgreeBody]
    ) -> CheckRoomAgreeResponse:
        """接口英文名：check_room_agree

        该接口用于查询群聊中外部成员的会话存档同意情况。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CheckRoomAgreeBody]
        :returns: CheckRoomAgreeResponse 对象，保留微信返回的业务字段。
        :rtype: CheckRoomAgreeResponse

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
        """接口英文名：check_single_agree

        该接口用于查询单聊中外部成员的会话存档同意情况。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CheckSingleAgreeBody]
        :returns: CheckSingleAgreeResponse 对象，保留微信返回的业务字段。
        :rtype: CheckSingleAgreeResponse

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
        """接口英文名：get_permit_user_list

        该接口用于获取会话内容存档开启成员列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetPermitUserListBody]
        :returns: GetPermitUserListResponse 对象，保留微信返回的业务字段。
        :rtype: GetPermitUserListResponse

        https://developer.work.weixin.qq.com/document/path/91614
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/msgaudit/get_permit_user_list",
            json=wire_body(GetPermitUserListBody, fields),
            result_processor=response_parser(GetPermitUserListResponse),
        )

    async def get_robot_info(self, *, robot_id: str) -> GetRobotInfoResponse:
        """接口英文名：get_robot_info

        该接口用于获取会话内容。

        :type robot_id: str
        :returns: GetRobotInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetRobotInfoResponse

        https://developer.work.weixin.qq.com/document/path/91774
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/msgaudit/get_robot_info",
            params={"robot_id": robot_id},
            result_processor=response_parser(GetRobotInfoResponse),
        )


MsgauditAPI = MsgAuditAPI
