# Generated from src/work/api/meeting/real_control.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.meeting.real_control import (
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


class RealControlAPI(WorkAPI):
    async def close_screen_share(
        self, **fields: Unpack[CloseScreenShareBody]
    ) -> StatusResponse:
        """接口英文名：close_screen_share

        该接口用于关闭成员屏幕共享。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CloseScreenShareBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：dismiss

        该接口用于结束会议。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DismissBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：kickout_users

        该接口用于移出成员。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[KickOutUsersBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：manage_waiting_room_users

        该接口用于管理等候室成员。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ManageWaitingRoomUsersBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：mute_user

        该接口用于静音成员。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[MuteUserBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：set

        该接口用于管理会中设置。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：set_cohost

        该接口用于管理联席主持人。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetCoHostBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：set_nicknames

        该接口用于修改成员在会中显示的昵称。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetNicknamesBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：switch_user_video

        该接口用于关闭或开启成员视频。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SwitchUserVideoBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
