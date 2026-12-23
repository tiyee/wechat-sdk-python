"""企业微信待办的数据模型."""

from typing import Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, JSONValue
from ...core.models import StatusResponse as StatusResponse


class GetBody(TypedDict, total=False):
    """获取待办详情的 JSON 业务字段.

    Attributes:
        todo_id: 待办事项 ID。
    """

    todo_id: Required[str]


class GetResponse(StatusResponse):
    """获取待办详情的返回字段.

    Attributes:
        content: 待办内容。
        creator: 待办创建人ID。
        status: 待办状态。
        create_time: 待办创建时间戳。
        attendees: 参会人。
        end_time: 待办截止时间戳。
        reminders: 提醒列表。
    """

    content: Optional[str] = Field(None, description="待办内容")
    creator: Optional[str] = Field(None, description="待办创建人ID")
    status: Optional[int] = Field(None, description="待办状态")
    create_time: Optional[int] = Field(None, description="待办创建时间戳")
    attendees: JSONValue = Field(None, description="attendees")
    end_time: Optional[int] = Field(None, description="待办截止时间戳")
    reminders: JSONValue = Field(None, description="reminders")


class UpdateBody(TypedDict, total=False):
    """更新待办状态的 JSON 业务字段.

    Attributes:
        todo_id: 待办事项 ID。
        status: 状态。
        attendees: 参会人。
    """

    todo_id: Required[str]
    status: int
    attendees: list[JSONObject]
