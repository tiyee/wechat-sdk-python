"""企业微信安全管理员操作日志的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, StatusResponse


class ListBody(TypedDict, total=False):
    """获取管理端操作日志的 JSON 业务字段.

    Attributes:
        start_time: 开始时间。
        end_time: 结束时间。
        oper_type: 操作类型。
        user_id: 用户 ID。协议字段为 userid。
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    start_time: Required[int]
    end_time: Required[int]
    oper_type: int
    user_id: Annotated[str, Field(alias="userid")]
    cursor: str
    limit: int


class ListResponse(StatusResponse):
    """获取管理端操作日志的返回字段.

    Attributes:
        has_more: 是否还有下一页。
        next_cursor: 下一页的分页游标。
        record_list: 记录列表。
    """

    has_more: Optional[bool] = Field(None, description="是否还有下一页")
    next_cursor: Optional[str] = Field(None, description="下一页的分页游标")
    record_list: Optional[list[JSONObject]] = Field(None, description="记录列表")
