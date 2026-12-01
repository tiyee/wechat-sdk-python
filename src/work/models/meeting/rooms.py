from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject
from wechat_sdk.core.models import StatusResponse as StatusResponse


class BookBody(TypedDict, total=False):
    """预定Rooms会议室的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    meeting_room_id_list: Required[list[str]]
    subject_visible: bool


class BookResponse(StatusResponse):
    """预定Rooms会议室的返回字段。"""

    meeting_room_list: Optional[list[JSONObject]] = Field(
        None, description="Rooms会议室对象列表，详见MeetingRoom"
    )


class CallBody(TypedDict, total=False):
    """呼叫Rooms会议室的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    meeting_room_id: str
    mra_address: JSONObject


class CallResponse(StatusResponse):
    """呼叫Rooms会议室的返回字段。"""

    invite_id: Optional[str] = Field(None, description="呼叫 ID")


class CancelCallBody(TypedDict, total=False):
    """取消呼叫Rooms会议室的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    invite_id: Required[str]
    meeting_room_id: str
    mra_address: JSONObject


class GetConfigBody(TypedDict, total=False):
    """获取Rooms会议室配置项的 JSON 业务字段。"""

    meeting_room_id: Required[str]


class GetConfigResponse(StatusResponse):
    """获取Rooms会议室配置项的返回字段。"""

    meeting_settings: Optional[JSONObject] = Field(
        None, description="Rooms会议室会议配置对象，详见MeetingSettings"
    )
    record_settings: Optional[JSONObject] = Field(
        None, description="Rooms会议室录制配置对象，详见RecordSettings"
    )


class GetInfoBody(TypedDict, total=False):
    """获取Rooms会议室详情的 JSON 业务字段。"""

    meeting_room_id: Required[str]


class GetInfoResponse(StatusResponse):
    """获取Rooms会议室详情的返回字段。"""

    basic_info: Optional[JSONObject] = Field(
        None, description="Rooms会议室基本信息，详见BasicInfo"
    )
    account_info: Optional[JSONObject] = Field(
        None, description="Rooms会议室账号信息，详见AccountInfo"
    )
    hardware_info: Optional[JSONObject] = Field(
        None, description="Rooms会议室硬件信息，详见HardwareInfo"
    )
    pmi_info: Optional[JSONObject] = Field(
        None, description="Rooms会议室PMI信息，详见PMIInfo"
    )
    monitor_status: Optional[int] = Field(None, description="告警通知状态：")
    is_allow_call: Optional[bool] = Field(None, description="是否允许被呼叫：")
    scheduled_status: Optional[int] = Field(None, description="预定状态：")


class GetInventoryResponse(StatusResponse):
    """获取Rooms会议室资源的返回字段。"""

    normal_count: Optional[int] = Field(None, description="普通设备数")
    special_count: Optional[int] = Field(None, description="专款设备数")
    normal_used_count: Optional[int] = Field(None, description="普通设备使用数")
    special_used_count: Optional[int] = Field(None, description="专款设备使用数")
    normal_expired_count: Optional[int] = Field(None, description="普通设备过期数")
    special_expired_count: Optional[int] = Field(None, description="专款设备过期数")


class GetResponseStatusBody(TypedDict, total=False):
    """获取Rooms会议室应答状态的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    meeting_room_id: str
    mra_address: JSONObject


class GetResponseStatusResponse(StatusResponse):
    """获取Rooms会议室应答状态的返回字段。"""

    status: Optional[int] = Field(None, description="应答状态：")
    response_time: Optional[str] = Field(None, description="最近一次应答时间")


class ListBody(TypedDict, total=False):
    """获取Rooms会议室列表的 JSON 业务字段。"""

    meeting_room_name: str
    cursor: str
    limit: int


class ListControllersBody(TypedDict, total=False):
    """获取控制器列表的 JSON 业务字段。"""

    controller_name: str
    cursor: str
    limit: int


class ListControllersResponse(StatusResponse):
    """获取控制器列表的返回字段。"""

    has_more: Optional[bool] = Field(None, description="是否还有更多Rooms会议室列表")
    next_cursor: Optional[str] = Field(
        None,
        description="分页用，has_more为true时，下一次拉取列表将该字段填入cursor字段",
    )
    controller_info_list: Optional[list[JSONObject]] = Field(
        None, description="Rooms会议室对象列表，详见ControllerInfo"
    )


class ListDevicesBody(TypedDict, total=False):
    """获取设备列表的 JSON 业务字段。"""

    meeting_room_name: str
    cursor: str
    limit: int


class ListDevicesResponse(StatusResponse):
    """获取设备列表的返回字段。"""

    has_more: Optional[bool] = Field(None, description="是否还有更多Rooms会议室列表")
    next_cursor: Optional[str] = Field(
        None,
        description="分页用，has_more为true时，下一次拉取列表将该字段填入cursor字段",
    )
    device_info_list: Optional[list[JSONObject]] = Field(
        None, description="设备信息对象列表，详见DeviceInfo"
    )


class ListMeetingsBody(TypedDict, total=False):
    """获取Rooms会议室下的会议列表的 JSON 业务字段。"""

    meeting_room_id: str
    rooms_id: str
    start_time: int
    end_time: int
    cursor: str
    limit: int


class ListMeetingsResponse(StatusResponse):
    """获取Rooms会议室下的会议列表的返回字段。"""

    has_more: Optional[bool] = Field(None, description="是否还有更多Rooms会议室列表")
    next_cursor: Optional[str] = Field(
        None,
        description="分页用，has_more为true时，下一次拉取列表将该字段填入cursor字段",
    )
    meeting_info_list: Optional[list[JSONObject]] = Field(
        None, description="会议对象列表，详见MeetingInfo"
    )


class ListResponse(StatusResponse):
    """获取Rooms会议室列表的返回字段。"""

    has_more: Optional[bool] = Field(None, description="是否还有更多Rooms会议室列表")
    next_cursor: Optional[str] = Field(
        None,
        description="分页用，has_more为true时，下一次拉取列表将该字段填入cursor字段",
    )
    meeting_room_list: Optional[list[JSONObject]] = Field(
        None, description="Rooms会议室对象列表，详见MeetingRoom"
    )


class ReleaseBody(TypedDict, total=False):
    """释放Rooms会议室的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    meeting_room_id_list: Required[list[str]]
