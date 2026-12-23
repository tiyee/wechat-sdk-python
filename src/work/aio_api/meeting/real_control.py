# Generated from src/work/api/meeting/real_control.py by tools/generate_aio_api.py.
"""企业微信会议会中控制接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ...models.meeting.real_control import (
    CloseScreenShareBody,
    DismissBody,
    KickOutUsersBody,
    ManageWaitingRoomUsersBody,
    MuteUserBody,
    SetBody,
    SetCoHostBody,
    SetNicknamesBody,
    SwitchUserVideoBody,
)
from .. import WorkAPI


class RealControlAPI(WorkAPI):
    """企业微信会议会中控制接口."""

    async def close_screen_share(
        self, **fields: Unpack[CloseScreenShareBody]
    ) -> StatusResponse:
        """接口英文名：close_screen_share.

        该接口用于关闭成员屏幕共享。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[CloseScreenShareBody]): 必填参数为 meeting_id、operated_user。按 CloseScreenShareBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98185
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/realcontrol/close_screen_share",
            json=self._checked_body(CloseScreenShareBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    async def dismiss(self, **fields: Unpack[DismissBody]) -> StatusResponse:
        """接口英文名：dismiss.

        该接口用于结束会议。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[DismissBody]): 必填参数为 meeting_id。按 DismissBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98187
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/realcontrol/dismiss",
            json=self._checked_body(DismissBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    async def kick_out_users(
        self, **fields: Unpack[KickOutUsersBody]
    ) -> StatusResponse:
        """接口英文名：kickout_users.

        该接口用于移出成员。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[KickOutUsersBody]): 必填参数为 meeting_id、allow_rejoin、operated_users。按 KickOutUsersBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98181
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/realcontrol/kickout_users",
            json=self._checked_body(KickOutUsersBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    async def manage_waiting_room_users(
        self, **fields: Unpack[ManageWaitingRoomUsersBody]
    ) -> StatusResponse:
        """接口英文名：manage_waiting_room_users.

        该接口用于管理等候室成员。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[ManageWaitingRoomUsersBody]): 必填参数为 meeting_id、operate_type、operated_users。按 ManageWaitingRoomUsersBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98186
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/realcontrol/manage_waiting_room_users",
            json=self._checked_body(ManageWaitingRoomUsersBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    async def mute_user(self, **fields: Unpack[MuteUserBody]) -> StatusResponse:
        """接口英文名：mute_user.

        该接口用于静音成员。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[MuteUserBody]): 必填参数为 meeting_id、option、operated_user。按 MuteUserBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98184
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/realcontrol/mute_user",
            json=self._checked_body(MuteUserBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    async def set(self, **fields: Unpack[SetBody]) -> StatusResponse:
        """接口英文名：set.

        该接口用于管理会中设置。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[SetBody]): 必填参数为 meeting_id。按 SetBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98175
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/realcontrol/set",
            json=self._checked_body(SetBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    async def set_co_host(self, **fields: Unpack[SetCoHostBody]) -> StatusResponse:
        """接口英文名：set_cohost.

        该接口用于管理联席主持人。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[SetCoHostBody]): 必填参数为 meeting_id、action。按 SetCoHostBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98180
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/realcontrol/set_cohost",
            json=self._checked_body(SetCoHostBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    async def set_nicknames(self, **fields: Unpack[SetNicknamesBody]) -> StatusResponse:
        """接口英文名：set_nicknames.

        该接口用于修改成员在会中显示的昵称。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[SetNicknamesBody]): 必填参数为 meeting_id。按 SetNicknamesBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98188
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/realcontrol/set_nicknames",
            json=self._checked_body(SetNicknamesBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    async def switch_user_video(
        self, **fields: Unpack[SwitchUserVideoBody]
    ) -> StatusResponse:
        """接口英文名：switch_user_video.

        该接口用于关闭或开启成员视频。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[SwitchUserVideoBody]): 必填参数为 meeting_id、operated_user。按 SwitchUserVideoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98189
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/realcontrol/switch_user_video",
            json=self._checked_body(SwitchUserVideoBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    kickout_users = kick_out_users
    set_cohost = set_co_host


RealcontrolAPI = RealControlAPI
