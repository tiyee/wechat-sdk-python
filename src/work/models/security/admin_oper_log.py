from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue, StatusResponse


class ListBody(TypedDict, total=False):
    """获取管理端操作日志的 JSON 业务字段。"""

    start_time: Required[int]
    end_time: Required[int]
    oper_type: int
    user_id: Annotated[str, Field(alias="userid")]
    cursor: JSONValue
    limit: int


class ListResponse(StatusResponse):
    """获取管理端操作日志的返回字段。"""

    has_more: Optional[bool] = Field(None, description="是否还有下一页")
    next_cursor: Optional[str] = Field(None, description="下一页的分页游标")
    record_list: Optional[list[JSONObject]] = Field(None, description="记录列表")
