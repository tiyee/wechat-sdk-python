from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class CreateBody(TypedDict, total=False):
    """创建群聊会话的 JSON 业务字段。"""

    name: JSONValue
    owner: JSONValue
    userlist: Required[list[JSONValue]]
    chatid: JSONValue


class CreateResponse(StatusResponse):
    """创建群聊会话的返回字段。"""

    chatid: JSONValue = Field(None, description="群聊的唯一标志")


class GetResponse(StatusResponse):
    """获取群聊会话的返回字段。"""

    chat_info: JSONValue = Field(None, description="群聊信息")


class UpdateBody(TypedDict, total=False):
    """修改群聊会话的 JSON 业务字段。"""

    chatid: Required[JSONValue]
    name: JSONValue
    owner: JSONValue
    add_user_list: list[JSONValue]
    del_user_list: list[JSONValue]
