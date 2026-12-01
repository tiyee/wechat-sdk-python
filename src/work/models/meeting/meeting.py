from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class CancelBody(TypedDict, total=False):
    """取消预约会议的 JSON 业务字段。"""

    meeting_id: Required[Annotated[JSONValue, Field(alias="meetingid")]]
    sub_meeting_id: Annotated[JSONValue, Field(alias="sub_meetingid")]


class CheckDeviceInMeetingBody(TypedDict, total=False):
    """获取成员设备是否入会的 JSON 业务字段。"""

    user_id: Required[Annotated[str, Field(alias="userid")]]
    instance_id_list: list[JSONValue]
    meeting_id_list: Required[Annotated[list[str], Field(alias="meetingid_list")]]


class CheckDeviceInMeetingResponse(StatusResponse):
    """获取成员设备是否入会的返回字段。"""

    result_list: JSONValue = Field(None, description="result_list")


class CreateBody(TypedDict, total=False):
    """创建预约会议的 JSON 业务字段。"""

    admin_user_id: Required[Annotated[JSONValue, Field(alias="admin_userid")]]
    title: Required[JSONValue]
    meeting_start: JSONValue
    meeting_duration: JSONValue
    description: JSONValue
    location: JSONValue
    agent_id: Annotated[JSONValue, Field(alias="agentid")]
    invitees: JSONObject
    settings: JSONObject
    cal_id: JSONValue
    reminders: JSONObject
    guests: JSONValue


class CreateCustomerShortUrlBody(TypedDict, total=False):
    """创建用户专属参会链接的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    customer_data: Required[str]


class CreateCustomerShortUrlResponse(StatusResponse):
    """创建用户专属参会链接的返回字段。"""

    meeting_short_url_customer_data: JSONValue = Field(
        None, description="用户专属参会链接对象"
    )


class CreateResponse(StatusResponse):
    """创建预约会议的返回字段。"""

    meeting_id: JSONValue = Field(
        None,
        alias="meetingid",
        description="会议id，通过此id可调用“进入会议”接口(包括小程序接口和JS-SDK接口)，以向参会人提供便捷入会入口",
    )
    excess_users: JSONValue = Field(
        None,
        description="参会人中包含无效会议账号的userid，仅在购买会议专业版企业由于部分参会人无有效会议账号时返回",
    )
    meeting_code: Optional[str] = Field(None, description="会议号")
    meeting_link: Optional[str] = Field(None, description="入会链接")


class GetAttendeeListBody(TypedDict, total=False):
    """获取已参会成员列表的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    sub_meeting_id: Annotated[str, Field(alias="sub_meetingid")]
    start_time: int
    end_time: int
    cursor: str
    limit: int


class GetAttendeeListResponse(StatusResponse):
    """获取已参会成员列表的返回字段。"""

    has_more: Optional[bool] = Field(None, description="是否还有待拉取的成员列表")
    next_cursor: Optional[str] = Field(
        None, description="分页用，下一次拉取列表将该字段填入cursor字段"
    )
    attendees: Optional[list[JSONObject]] = Field(
        None, description="参会人列表，详见Attendee"
    )


class GetCustomerShortUrlBody(TypedDict, total=False):
    """获取用户专属参会链接的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class GetCustomerShortUrlResponse(StatusResponse):
    """获取用户专属参会链接的返回字段。"""

    meeting_short_url_customer_data_list: Optional[list[JSONObject]] = Field(
        None, description="用户专属参会链接对象列表"
    )


class GetGuestsBody(TypedDict, total=False):
    """获取会议嘉宾列表的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class GetGuestsResponse(StatusResponse):
    """获取会议嘉宾列表的返回字段。"""

    meeting_id: Optional[str] = Field(None, alias="meetingid", description="会议ID")
    meeting_code: Optional[str] = Field(None, description="入会码")
    title: Optional[str] = Field(None, description="会议主题")
    guests: Optional[list[JSONObject]] = Field(None, description="嘉宾列表，详见Guest")


class GetInfoBody(TypedDict, total=False):
    """获取会议详情的 JSON 业务字段。"""

    meeting_id: Annotated[JSONValue, Field(alias="meetingid")]
    meeting_code: JSONValue
    sub_meeting_id: Annotated[JSONValue, Field(alias="sub_meetingid")]


class GetInfoResponse(StatusResponse):
    """获取会议详情的返回字段。"""

    admin_user_id: JSONValue = Field(
        None, alias="admin_userid", description="会议管理员的userId"
    )
    title: JSONValue = Field(None, description="会议的标题，最大60个字节")
    meeting_start: JSONValue = Field(None, description="会议开始时间的unix时间戳")
    meeting_duration: JSONValue = Field(None, description="会议时长")
    description: JSONValue = Field(None, description="会议的描述，最大600字节")
    location: JSONValue = Field(None, description="会议地点,最多128个字符")
    main_department: JSONValue = Field(None, description="发起人所在部门")
    status: JSONValue = Field(
        None,
        description="会议的状态，1：待开始，2：会议中，3：已结束，4：已取消，5：已过期",
    )
    agent_id: JSONValue = Field(None, alias="agentid", description="agentid")
    attendees: JSONValue = Field(None, description="会议成员")
    settings: JSONValue = Field(None, description="会议配置，详见Settings")
    cal_id: JSONValue = Field(None, description="cal_id")
    reminders: JSONValue = Field(None, description="重复会议相关配置，详见Reminders")
    meeting_code: JSONValue = Field(None, description="会议号")
    meeting_link: JSONValue = Field(None, description="入会链接")


class GetInviteesBody(TypedDict, total=False):
    """获取会议受邀成员列表的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    cursor: str


class GetInviteesResponse(StatusResponse):
    """获取会议受邀成员列表的返回字段。"""

    has_more: Optional[bool] = Field(None, description="是否还有尚未拉取的成员列表")
    next_cursor: Optional[str] = Field(
        None, description="当“has_more”为 true 时，下次查询时输入参数“cursor”的值"
    )
    invitees: Optional[list[JSONObject]] = Field(
        None, description="受邀成员列表，详见Invitee"
    )


class GetQualityBody(TypedDict, total=False):
    """获取会议健康度的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    sub_meeting_id: Annotated[str, Field(alias="sub_meetingid")]
    start_time: Required[int]
    cursor: str
    limit: int


class GetQualityResponse(StatusResponse):
    """获取会议健康度的返回字段。"""

    quality: Optional[int] = Field(None, description="健康度：")
    audio_quality: Optional[int] = Field(None, description="音频质量：")
    video_quality: Optional[int] = Field(None, description="视频质量：")
    screen_share_quality: Optional[int] = Field(None, description="共享屏幕质量：")
    network_quality: Optional[int] = Field(None, description="网络质量：")
    problems: Optional[list[str]] = Field(None, description="告警的具体问题列表")
    attendees: Optional[list[JSONObject]] = Field(
        None,
        description="参会人员健康度列表（按成员入会时间正序排列，入会越早的在越上面",
    )
    next_cursor: Optional[str] = Field(
        None, description="分页用，下一次拉取列表将该字段填入cursor字段"
    )
    has_more: Optional[bool] = Field(None, description="是否还有待拉取的列表")


class GetRealTimeAttendeeListBody(TypedDict, total=False):
    """获取实时会中成员列表的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    sub_meeting_id: Annotated[str, Field(alias="sub_meetingid")]
    cursor: str
    limit: int


class GetRealTimeAttendeeListResponse(StatusResponse):
    """获取实时会中成员列表的返回字段。"""

    status: JSONValue = Field(None, description="status")
    has_more: Optional[bool] = Field(None, description="是否还有更多的成员列表")
    next_cursor: Optional[str] = Field(
        None, description="分页用，下一次拉取列表将该字段填入cursor字段"
    )
    attendees: Optional[list[JSONObject]] = Field(
        None, description="参会人列表，详见Attendee"
    )


class GetUserMeetingIdBody(TypedDict, total=False):
    """获取成员会议ID列表的 JSON 业务字段。"""

    user_id: Required[Annotated[str, Field(alias="userid")]]
    cursor: str
    begin_time: int
    end_time: int
    limit: int


class GetUserMeetingIdResponse(StatusResponse):
    """获取成员会议ID列表的返回字段。"""

    next_cursor: Optional[str] = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取，next_cursor为未返回或者为空字符串表示数据已取完",
    )
    meeting_id_list: Optional[list[str]] = Field(
        None, alias="meetingid_list", description="会议ID列表，可能为空"
    )


class SetGuestsBody(TypedDict, total=False):
    """更新会议嘉宾列表的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    guests: Required[list[JSONObject]]


class SetInviteesBody(TypedDict, total=False):
    """更新会议受邀成员列表的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    invitees: list[JSONObject]


class UpdateBody(TypedDict, total=False):
    """修改预约会议的 JSON 业务字段。"""

    meeting_id: Required[Annotated[JSONValue, Field(alias="meetingid")]]
    title: JSONValue
    meeting_start: JSONValue
    meeting_duration: JSONValue
    description: JSONValue
    location: JSONValue
    invitees: JSONObject
    settings: JSONObject
    cal_id: JSONValue
    reminders: JSONObject


class UpdateResponse(StatusResponse):
    """修改预约会议的返回字段。"""

    excess_users: JSONValue = Field(
        None,
        description="参会人中包含无效会议账号的userid，仅在购买会议专业版企业由于部分参会人无有效会议账号时返回",
    )


GetRealtimeAttendeeListBody = GetRealTimeAttendeeListBody
GetRealtimeAttendeeListResponse = GetRealTimeAttendeeListResponse
GetUserMeetingidBody = GetUserMeetingIdBody
GetUserMeetingidResponse = GetUserMeetingIdResponse
