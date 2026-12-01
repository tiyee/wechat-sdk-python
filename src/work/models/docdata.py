from typing import Optional

from pydantic import Field
from typing_extensions import TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class GetAuthInfoResponse(StatusResponse):
    """获取文件内容存档授权信息的返回字段。"""

    status: JSONValue = Field(None, description="授权状态，1-试用中")
    auth_scope: JSONValue = Field(None, description="auth_scope")
    begin_time: JSONValue = Field(
        None, description="如果授权状态status=1，该字段表示试用开始时间"
    )
    end_time: JSONValue = Field(
        None, description="如果授权状态status=1，该字段表示企业试用到期时间"
    )
    auth_user_count: JSONValue = Field(None, description="企业授权存档范围的去重人数")


class GetAuthUserListBody(TypedDict, total=False):
    """获取文件内容存档授权成员列表的 JSON 业务字段。"""

    cursor: str
    limit: JSONValue


class GetAuthUserListResponse(StatusResponse):
    """获取文件内容存档授权成员列表的返回字段。"""

    auth_user_list: JSONValue = Field(None, description="生效成员列表，详见**AuthUser")
    next_cursor: Optional[str] = Field(
        None, description="下一次查询时使用，将值填到请求包的cursor字段中"
    )
    has_more: JSONValue = Field(None, description="是否还有更多未拉取的数据，1：是")
