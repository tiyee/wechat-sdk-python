from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class GetBody(TypedDict, total=False):
    """根据会议室预定ID查询预定详情的 JSON 业务字段。"""

    meetingroom_id: Required[JSONValue]
    booking_id: Required[JSONValue]


class GetResponse(StatusResponse):
    """根据会议室预定ID查询预定详情的返回字段。"""

    meetingroom_id: JSONValue = Field(None, description="会议室id")
    schedule: JSONValue = Field(None, description="该会议室的预定情况")
