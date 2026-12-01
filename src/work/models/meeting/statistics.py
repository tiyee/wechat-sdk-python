from typing import Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, StatusResponse


class GetStartListBody(TypedDict, total=False):
    """获取会议发起记录的 JSON 业务字段。"""

    type: Required[int]
    begin_time: Required[int]
    end_time: Required[int]
    limit: int
    cursor: str


class GetStartListResponse(StatusResponse):
    """获取会议发起记录的返回字段。"""

    next_cursor: Optional[str] = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取",
    )
    meeting_list: Optional[list[JSONObject]] = Field(
        None, description="发起会议成功或失败的记录信息，取决于请求中的type参数"
    )
