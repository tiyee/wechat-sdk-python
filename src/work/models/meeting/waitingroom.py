from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue, StatusResponse


class GetCurrentUserListBody(TypedDict, total=False):
    """获取实时等候室成员列表的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    limit: int
    cursor: str


class GetCurrentUserListResponse(StatusResponse):
    """获取实时等候室成员列表的返回字段。"""

    has_more: Optional[bool] = Field(None, description="是否还有未拉取的成员列表")
    next_cursor: Optional[str] = Field(
        None, description="当has_more=true时有值，下次请求将该字段赋值给cursor字段"
    )
    user_list: Optional[list[JSONObject]] = Field(
        None, description="等候室人员对象数组"
    )


class GetUserListBody(TypedDict, total=False):
    """获取等候室成员记录的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    limit: int
    cursor: str


class GetUserListResponse(StatusResponse):
    """获取等候室成员记录的返回字段。"""

    has_more: Optional[bool] = Field(None, description="是否还有更多成员列表")
    next_cursor: Optional[str] = Field(
        None, description="当has_more=true时有值，下次请求将该字段赋值给cursor字段"
    )
    user_list: JSONValue = Field(None, description="user_list")
