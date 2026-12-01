from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class GetBody(TypedDict, total=False):
    """根据会议室预定ID查询预定详情的 JSON 业务字段。"""

    meeting_room_id: Required[Annotated[JSONValue, Field(alias="meetingroom_id")]]
    booking_id: Required[JSONValue]


class GetResponse(StatusResponse):
    """根据会议室预定ID查询预定详情的返回字段。"""

    meeting_room_id: JSONValue = Field(
        None, alias="meetingroom_id", description="会议室id"
    )
    schedule: JSONValue = Field(None, description="该会议室的预定情况")
