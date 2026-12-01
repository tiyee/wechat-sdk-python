from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class AddBody(TypedDict, total=False):
    """创建日历的 JSON 业务字段。"""

    calendar: Required[JSONObject]
    agent_id: Annotated[JSONValue, Field(alias="agentid")]


class AddResponse(StatusResponse):
    """创建日历的返回字段。"""

    cal_id: JSONValue = Field(None, description="日历ID")


class DelBody(TypedDict, total=False):
    """删除日历的 JSON 业务字段。"""

    cal_id: Required[JSONValue]


class GetBody(TypedDict, total=False):
    """获取日历的 JSON 业务字段。"""

    cal_id_list: Required[list[JSONValue]]


class GetResponse(StatusResponse):
    """获取日历的返回字段。"""

    calendar_list: JSONValue = Field(None, description="日历列表")


class UpdateBody(TypedDict, total=False):
    """更新日历的 JSON 业务字段。"""

    calendar: Required[JSONObject]
    skip_public_range: JSONValue
