"""企业微信办公会议室的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from .....core.models import JSONObject, JSONValue
from .....core.models import StatusResponse as StatusResponse


class AddBody(TypedDict, total=False):
    """添加会议室的 JSON 业务字段.

    Attributes:
        name: 名称。
        capacity: 容量。
        city: 城市。
        building: 楼栋。
        floor: 楼层。
        equipment: 设备信息。
        coordinate: 坐标。
        range: 适用范围。
    """

    name: Required[str]
    capacity: Required[int]
    city: str
    building: str
    floor: str
    equipment: list[int]
    coordinate: JSONObject
    range: JSONObject


class AddResponse(StatusResponse):
    """添加会议室的返回字段.

    Attributes:
        meeting_room_id: 会议室的id。协议字段为 meetingroom_id。
    """

    meeting_room_id: JSONValue = Field(
        None, alias="meetingroom_id", description="会议室的id"
    )


class BookBody(TypedDict, total=False):
    """预定会议室的 JSON 业务字段.

    Attributes:
        meeting_room_id: 会议室 ID。协议字段为 meetingroom_id。
        subject: 主题。
        start_time: 开始时间。
        end_time: 结束时间。
        booker: 预订人。
        attendees: 参会人。
    """

    meeting_room_id: Required[Annotated[int, Field(alias="meetingroom_id")]]
    subject: str
    start_time: Required[int]
    end_time: Required[int]
    booker: Required[str]
    attendees: list[str]


class BookByMeetingBody(TypedDict, total=False):
    """通过会议预定会议室的 JSON 业务字段.

    Attributes:
        meeting_room_id: 会议室 ID。协议字段为 meetingroom_id。
        meeting_id: 会议 ID。协议字段为 meetingid。
        booker: 预订人。
    """

    meeting_room_id: Required[Annotated[int, Field(alias="meetingroom_id")]]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    booker: Required[str]


class BookByMeetingResponse(StatusResponse):
    """通过会议预定会议室的返回字段.

    Attributes:
        booking_id: 会议室的预定的id。
        conflict_date: 会议室冲突日期列表，为当天0点的时间戳。
    """

    booking_id: JSONValue = Field(None, description="会议室的预定的id")
    conflict_date: JSONValue = Field(
        None, description="会议室冲突日期列表，为当天0点的时间戳"
    )


class BookByScheduleBody(TypedDict, total=False):
    """通过日程预定会议室的 JSON 业务字段.

    Attributes:
        meeting_room_id: 会议室 ID。协议字段为 meetingroom_id。
        schedule_id: 日程 ID。
        booker: 预订人。
    """

    meeting_room_id: Required[Annotated[int, Field(alias="meetingroom_id")]]
    schedule_id: Required[str]
    booker: Required[str]


class BookByScheduleResponse(StatusResponse):
    """通过日程预定会议室的返回字段.

    Attributes:
        booking_id: 会议室的预定的id。
        conflict_date: 会议室冲突日期列表，为当天0点的时间戳。
    """

    booking_id: JSONValue = Field(None, description="会议室的预定的id")
    conflict_date: JSONValue = Field(
        None, description="会议室冲突日期列表，为当天0点的时间戳"
    )


class BookResponse(StatusResponse):
    """预定会议室的返回字段.

    Attributes:
        booking_id: 会议室的预定id。
        schedule_id: 会议关联日程的id。
    """

    booking_id: JSONValue = Field(None, description="会议室的预定id")
    schedule_id: JSONValue = Field(None, description="会议关联日程的id")


class CancelBookBody(TypedDict, total=False):
    """取消预定会议室的 JSON 业务字段.

    Attributes:
        booking_id: 预订 ID。
        keep_schedule: 是否保留日程。
        cancel_date: 取消日期。
    """

    booking_id: Required[str]
    keep_schedule: int
    cancel_date: int


class DelBody(TypedDict, total=False):
    """删除会议室的 JSON 业务字段.

    Attributes:
        meeting_room_id: 会议室 ID。协议字段为 meetingroom_id。
    """

    meeting_room_id: Required[Annotated[int, Field(alias="meetingroom_id")]]


class EditBody(TypedDict, total=False):
    """编辑会议室的 JSON 业务字段.

    Attributes:
        meeting_room_id: 会议室 ID。协议字段为 meetingroom_id。
        name: 名称。
        capacity: 容量。
        city: 城市。
        building: 楼栋。
        floor: 楼层。
        equipment: 设备信息。
        coordinate: 坐标。
        range: 适用范围。
    """

    meeting_room_id: Required[Annotated[int, Field(alias="meetingroom_id")]]
    name: str
    capacity: int
    city: str
    building: str
    floor: str
    equipment: list[int]
    coordinate: JSONObject
    range: JSONObject


class GetBookingInfoBody(TypedDict, total=False):
    """查询会议室的预定信息的 JSON 业务字段.

    Attributes:
        meeting_room_id: 会议室 ID。协议字段为 meetingroom_id。
        start_time: 开始时间。
        end_time: 结束时间。
        city: 城市。
        building: 楼栋。
        floor: 楼层。
    """

    meeting_room_id: Annotated[int, Field(alias="meetingroom_id")]
    start_time: int
    end_time: int
    city: str
    building: str
    floor: str


class GetBookingInfoResponse(StatusResponse):
    """查询会议室的预定信息的返回字段.

    Attributes:
        booking_list: 会议室预订信息列表。
    """

    booking_list: JSONValue = Field(None, description="会议室预订信息列表")


class ListBody(TypedDict, total=False):
    """查询会议室的 JSON 业务字段.

    Attributes:
        city: 城市。
        building: 楼栋。
        floor: 楼层。
        equipment: 设备信息。
    """

    city: str
    building: str
    floor: str
    equipment: list[int]


class ListResponse(StatusResponse):
    """查询会议室的返回字段.

    Attributes:
        meeting_room_list: 满足条件的会议室列表。协议字段为 meetingroom_list。
    """

    meeting_room_list: JSONValue = Field(
        None, alias="meetingroom_list", description="满足条件的会议室列表"
    )
