"""企业微信会议会中控制的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject
from ....core.models import StatusResponse as StatusResponse


class CloseScreenShareBody(TypedDict, total=False):
    """关闭成员屏幕共享的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        operated_user: 被操作用户。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    operated_user: Required[JSONObject]


class DismissBody(TypedDict, total=False):
    """结束会议的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        force_dismiss: 是否强制解散。
        retrieve_code: 提取码。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    force_dismiss: int
    retrieve_code: int


class KickOutUsersBody(TypedDict, total=False):
    """移出成员的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        allow_rejoin: 是否允许重新加入。
        operated_users: 被操作用户列表。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    allow_rejoin: Required[bool]
    operated_users: Required[list[JSONObject]]


class ManageWaitingRoomUsersBody(TypedDict, total=False):
    """管理等候室成员的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        operate_type: 操作类型。
        allow_rejoin: 是否允许重新加入。
        operated_users: 被操作用户列表。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    operate_type: Required[int]
    allow_rejoin: bool
    operated_users: Required[list[JSONObject]]


class MuteUserBody(TypedDict, total=False):
    """静音成员的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        option: 选项。
        operated_user: 被操作用户。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    option: Required[str]
    operated_user: Required[JSONObject]


class SetBody(TypedDict, total=False):
    """管理会中设置的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        mute_all: 是否全体静音。
        allow_unmute_self: 是否允许自行解除静音。
        enable_enter_mute: 是否开启入会静音。
        meeting_locked: 是否锁定会议。
        hide_meeting_code_password: 是否隐藏会议号和密码。
        allow_chat: 是否允许聊天。
        allow_share_screen: 是否允许共享屏幕。
        allow_external_user: 是否允许外部用户。
        play_ivr_on_join: 入会时是否播放语音提示。
        enable_waiting_room: 是否启用等候室。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    mute_all: bool
    allow_unmute_self: bool
    enable_enter_mute: int
    meeting_locked: bool
    hide_meeting_code_password: bool
    allow_chat: int
    allow_share_screen: bool
    allow_external_user: bool
    play_ivr_on_join: bool
    enable_waiting_room: bool


class SetCoHostBody(TypedDict, total=False):
    """管理联席主持人的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        action: 是否将指定成员设为联席主持人。
        operated_user: 被操作用户。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    action: Required[bool]
    operated_user: JSONObject


class SetNicknamesBody(TypedDict, total=False):
    """修改成员在会中显示的昵称的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        operated_users: 被操作用户列表。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    operated_users: list[JSONObject]


class SwitchUserVideoBody(TypedDict, total=False):
    """关闭或开启成员视频的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        video: 是否开启成员视频。
        operated_user: 被操作用户。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    video: bool
    operated_user: Required[JSONObject]


KickoutUsersBody = KickOutUsersBody
SetCohostBody = SetCoHostBody
