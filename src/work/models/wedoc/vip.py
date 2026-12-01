from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class BatchAddBody(TypedDict, total=False):
    """分配高级功能账号的 JSON 业务字段。"""

    userid_list: Required[list[JSONValue]]


class BatchAddResponse(StatusResponse):
    """分配高级功能账号的返回字段。"""

    succ_userid_list: JSONValue = Field(
        None, description="分配成功的userid列表，包括已经是高级功能账号的userid"
    )
    fail_userid_list: JSONValue = Field(None, description="分配失败的userid列表")


class BatchDelBody(TypedDict, total=False):
    """取消高级功能账号的 JSON 业务字段。"""

    userid_list: Required[list[JSONValue]]


class BatchDelResponse(StatusResponse):
    """取消高级功能账号的返回字段。"""

    succ_userid_list: JSONValue = Field(None, description="撤销分配成功的userid列表")
    fail_userid_list: JSONValue = Field(None, description="撤销分配失败的userid列表")


class ListBody(TypedDict, total=False):
    """获取高级功能账号列表的 JSON 业务字段。"""

    cursor: JSONValue
    limit: JSONValue


class ListResponse(StatusResponse):
    """获取高级功能账号列表的返回字段。"""

    has_more: JSONValue = Field(None, description="是否还有更多数据未获取")
    next_cursor: JSONValue = Field(None, description="下一次请求的cursor值")
    userid_list: JSONValue = Field(None, description="符合条件的企业成员userid列表")
