"""企业微信微文档高级功能账号的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONValue, StatusResponse


class BatchAddBody(TypedDict, total=False):
    """分配高级功能账号的 JSON 业务字段.

    Attributes:
        user_id_list: 用户 ID 列表。协议字段为 userid_list。
    """

    user_id_list: Required[Annotated[list[str], Field(alias="userid_list")]]


class BatchAddResponse(StatusResponse):
    """分配高级功能账号的返回字段.

    Attributes:
        succ_user_id_list: 分配成功的userid列表，包括已经是高级功能账号的userid。协议字段为 succ_userid_list。
        fail_user_id_list: 分配失败的userid列表。协议字段为 fail_userid_list。
    """

    succ_user_id_list: JSONValue = Field(
        None,
        alias="succ_userid_list",
        description="分配成功的userid列表，包括已经是高级功能账号的userid",
    )
    fail_user_id_list: JSONValue = Field(
        None, alias="fail_userid_list", description="分配失败的userid列表"
    )


class BatchDelBody(TypedDict, total=False):
    """取消高级功能账号的 JSON 业务字段.

    Attributes:
        user_id_list: 用户 ID 列表。协议字段为 userid_list。
    """

    user_id_list: Required[Annotated[list[str], Field(alias="userid_list")]]


class BatchDelResponse(StatusResponse):
    """取消高级功能账号的返回字段.

    Attributes:
        succ_user_id_list: 撤销分配成功的userid列表。协议字段为 succ_userid_list。
        fail_user_id_list: 撤销分配失败的userid列表。协议字段为 fail_userid_list。
    """

    succ_user_id_list: JSONValue = Field(
        None, alias="succ_userid_list", description="撤销分配成功的userid列表"
    )
    fail_user_id_list: JSONValue = Field(
        None, alias="fail_userid_list", description="撤销分配失败的userid列表"
    )


class ListBody(TypedDict, total=False):
    """获取高级功能账号列表的 JSON 业务字段.

    Attributes:
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    cursor: str
    limit: int


class ListResponse(StatusResponse):
    """获取高级功能账号列表的返回字段.

    Attributes:
        has_more: 是否还有更多数据未获取。
        next_cursor: 下一次请求的cursor值。
        user_id_list: 符合条件的企业成员userid列表。协议字段为 userid_list。
    """

    has_more: JSONValue = Field(None, description="是否还有更多数据未获取")
    next_cursor: JSONValue = Field(None, description="下一次请求的cursor值")
    user_id_list: JSONValue = Field(
        None, alias="userid_list", description="符合条件的企业成员userid列表"
    )
