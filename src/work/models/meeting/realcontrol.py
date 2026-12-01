from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class CloseScreenShareBody(TypedDict, total=False):
    """关闭成员屏幕共享的 JSON 业务字段。"""

    meetingid: Required[str]
    operated_user: Required[JSONObject]


class DismissBody(TypedDict, total=False):
    """结束会议的 JSON 业务字段。"""

    meetingid: Required[str]
    force_dismiss: int
    retrieve_code: int


class KickoutUsersBody(TypedDict, total=False):
    """移出成员的 JSON 业务字段。"""

    meetingid: Required[str]
    allow_rejoin: Required[bool]
    operated_users: Required[list[JSONObject]]


class ManageWaitingRoomUsersBody(TypedDict, total=False):
    """管理等候室成员的 JSON 业务字段。"""

    meetingid: Required[str]
    operate_type: Required[int]
    allow_rejoin: bool
    operated_users: Required[list[JSONObject]]


class MuteUserBody(TypedDict, total=False):
    """静音成员的 JSON 业务字段。"""

    meetingid: Required[str]
    option: Required[JSONValue]
    operated_user: Required[JSONObject]


class SetBody(TypedDict, total=False):
    """管理会中设置的 JSON 业务字段。"""

    meetingid: Required[str]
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


class SetCohostBody(TypedDict, total=False):
    """管理联席主持人的 JSON 业务字段。"""

    meetingid: Required[str]
    action: Required[bool]
    operated_user: JSONObject


class SetNicknamesBody(TypedDict, total=False):
    """修改成员在会中显示的昵称的 JSON 业务字段。"""

    meetingid: Required[str]
    operated_users: list[JSONValue]


class SwitchUserVideoBody(TypedDict, total=False):
    """关闭或开启成员视频的 JSON 业务字段。"""

    meetingid: Required[str]
    video: bool
    operated_user: Required[JSONObject]
