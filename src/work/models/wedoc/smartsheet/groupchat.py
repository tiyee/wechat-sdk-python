from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetBody(TypedDict, total=False):
    """获取群聊会话的 JSON 业务字段。"""

    doc_id: Required[Annotated[JSONValue, Field(alias="docid")]]
    chat_id: Required[JSONValue]


class GetResponse(StatusResponse):
    """获取群聊会话的返回字段。"""

    name: JSONValue = Field(None, description="群聊名称")
    owner: JSONValue = Field(None, description="群主")
    user_list: JSONValue = Field(None, description="群成员列表，仅返回当前企业成员列表")


class ListBody(TypedDict, total=False):
    """获取群聊列表的 JSON 业务字段。"""

    doc_id: Required[Annotated[JSONValue, Field(alias="docid")]]
    cursor: JSONValue
    limit: JSONValue


class ListResponse(StatusResponse):
    """获取群聊列表的返回字段。"""

    has_more: JSONValue = Field(None, description="是否还有更多数据未获取")
    next_cursor: JSONValue = Field(None, description="下一次请求的cursor值")
    chat_id_list: JSONValue = Field(None, description="符合条件的群聊chatid列表")


class UpdateBody(TypedDict, total=False):
    """修改群聊会话的 JSON 业务字段。"""

    doc_id: Required[Annotated[JSONValue, Field(alias="docid")]]
    chat_id: Required[JSONValue]
    owner: JSONValue
    add_user_list: list[JSONValue]
    del_user_list: list[JSONValue]
