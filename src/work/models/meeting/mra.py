from typing import Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject
from wechat_sdk.core.models import StatusResponse as StatusResponse


class HangupBody(TypedDict, total=False):
    """挂断 MRA 呼叫的 JSON 业务字段。"""

    meetingid: Required[str]
    mra: JSONObject


class QueryStatusBody(TypedDict, total=False):
    """获取 MRA 状态信息的 JSON 业务字段。"""

    meetingid: Required[str]
    tmp_openid: Required[str]


class QueryStatusResponse(StatusResponse):
    """获取 MRA 状态信息的返回字段。"""

    tmp_openid: Optional[str] = Field(
        None, description="被查询成员当场会议的成员临时 ID"
    )
    instance_id: Optional[int] = Field(None, description="被查询成员的终端设备类型：")
    user_role: Optional[int] = Field(None, description="成员角色：")
    webinar_member_role: Optional[int] = Field(None, description="网络研讨会成员角色：")
    ip: Optional[str] = Field(None, description="成员的 IP 地址")
    name: Optional[str] = Field(None, description="成员当前显示名称")
    audio_state: Optional[bool] = Field(None, description="麦克风状态：")
    video_state: Optional[bool] = Field(None, description="摄像头状态：")
    screen_shared_state: Optional[bool] = Field(None, description="屏幕共享状态：")
    default_layout: Optional[int] = Field(None, description="当前成员的默认分屏设置：")
    raise_hands_state: Optional[bool] = Field(None, description="举手状态：")


class SetDefaultLayoutBody(TypedDict, total=False):
    """切换 MRA 默认布局的 JSON 业务字段。"""

    meetingid: Required[str]
    default_layout: Required[int]
    default_novideo_user: Required[int]
    mra: JSONObject


class SetRaiseHandBody(TypedDict, total=False):
    """设置 MRA 举手或手放下的 JSON 业务字段。"""

    meetingid: Required[str]
    raise_hand: Required[bool]
    mra: JSONObject
