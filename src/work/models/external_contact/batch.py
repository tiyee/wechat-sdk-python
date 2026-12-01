from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class GetByUserBody(TypedDict, total=False):
    """批量获取客户详情的 JSON 业务字段。"""

    user_id_list: Required[Annotated[list[JSONValue], Field(alias="userid_list")]]
    cursor: JSONValue
    limit: JSONValue


class GetByUserResponse(StatusResponse):
    """批量获取客户详情的返回字段。"""

    external_contact_list: JSONValue = Field(None, description="external_contact_list")
    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    fail_info: JSONValue = Field(None, description="fail_info")
