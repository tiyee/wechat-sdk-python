from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class AddAttendeesBody(TypedDict, total=False):
    """新增日程参与者的 JSON 业务字段。"""

    schedule_id: Required[str]
    attendees: list[JSONObject]


class AddBody(TypedDict, total=False):
    """创建日程的 JSON 业务字段。"""

    schedule: Required[JSONObject]
    agent_id: Annotated[JSONValue, Field(alias="agentid")]


class AddResponse(StatusResponse):
    """创建日程的返回字段。"""

    schedule_id: JSONValue = Field(None, description="日程ID")


class DelAttendeesBody(TypedDict, total=False):
    """删除日程参与者的 JSON 业务字段。"""

    schedule_id: Required[str]
    attendees: list[JSONObject]


class DelBody(TypedDict, total=False):
    """取消日程的 JSON 业务字段。"""

    schedule_id: Required[JSONValue]
    op_mode: JSONValue
    op_start_time: JSONValue


class GetBody(TypedDict, total=False):
    """获取日程的 JSON 业务字段。"""

    schedule_id_list: Required[list[JSONValue]]


class GetByCalendarBody(TypedDict, total=False):
    """获取日历下的日程列表的 JSON 业务字段。"""

    cal_id: Required[JSONValue]
    offset: JSONValue
    limit: JSONValue


class GetByCalendarResponse(StatusResponse):
    """获取日历下的日程列表的返回字段。"""

    schedule_list: JSONValue = Field(None, description="日程列表")


class GetResponse(StatusResponse):
    """获取日程的返回字段。"""

    schedule_list: JSONValue = Field(None, description="日程列表")


class UpdateBody(TypedDict, total=False):
    """更新日程的 JSON 业务字段。"""

    schedule: Required[JSONObject]
    op_mode: JSONValue
    op_start_time: JSONValue
    skip_attendees: JSONValue


class UpdateResponse(StatusResponse):
    """更新日程后返回的日程信息。"""

    schedule_id: Optional[str] = Field(
        None, description="部分更新重复日程时生成的新日程 ID"
    )
