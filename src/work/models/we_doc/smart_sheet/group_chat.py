"""企业微信智能表格群聊的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from .....core.models import JSONValue
from .....core.models import StatusResponse as StatusResponse


class GetBody(TypedDict, total=False):
    """获取群聊会话的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        chat_id: 会话 ID。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    chat_id: Required[str]


class GetResponse(StatusResponse):
    """获取群聊会话的返回字段.

    Attributes:
        name: 群聊名称。
        owner: 群主。
        user_list: 群成员列表，仅返回当前企业成员列表。
    """

    name: JSONValue = Field(None, description="群聊名称")
    owner: JSONValue = Field(None, description="群主")
    user_list: JSONValue = Field(None, description="群成员列表，仅返回当前企业成员列表")


class ListBody(TypedDict, total=False):
    """获取群聊列表的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    cursor: str
    limit: int


class ListResponse(StatusResponse):
    """获取群聊列表的返回字段.

    Attributes:
        has_more: 是否还有更多数据未获取。
        next_cursor: 下一次请求的cursor值。
        chat_id_list: 符合条件的群聊chatid列表。
    """

    has_more: JSONValue = Field(None, description="是否还有更多数据未获取")
    next_cursor: JSONValue = Field(None, description="下一次请求的cursor值")
    chat_id_list: JSONValue = Field(None, description="符合条件的群聊chatid列表")


class UpdateBody(TypedDict, total=False):
    """修改群聊会话的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        chat_id: 会话 ID。
        owner: 所有者。
        add_user_list: 要添加的用户。
        del_user_list: 要移除的用户。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    chat_id: Required[str]
    owner: str
    add_user_list: list[str]
    del_user_list: list[str]
