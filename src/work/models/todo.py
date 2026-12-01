from typing import Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetBody(TypedDict, total=False):
    """获取待办详情的 JSON 业务字段。"""

    todo_id: Required[JSONValue]


class GetResponse(StatusResponse):
    """获取待办详情的返回字段。"""

    content: Optional[str] = Field(None, description="待办内容")
    creator: Optional[str] = Field(None, description="待办创建人ID")
    status: Optional[int] = Field(None, description="待办状态")
    create_time: Optional[int] = Field(None, description="待办创建时间戳")
    attendees: JSONValue = Field(None, description="attendees")
    end_time: Optional[int] = Field(None, description="待办截止时间戳")
    reminders: JSONValue = Field(None, description="reminders")


class UpdateBody(TypedDict, total=False):
    """更新待办状态的 JSON 业务字段。"""

    todo_id: Required[JSONValue]
    status: JSONValue
    attendees: list[JSONValue]
