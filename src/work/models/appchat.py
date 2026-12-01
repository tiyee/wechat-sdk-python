from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class CreateBody(TypedDict, total=False):
    """创建群聊会话的 JSON 业务字段。"""

    name: JSONValue
    owner: JSONValue
    user_list: Required[Annotated[list[JSONValue], Field(alias="userlist")]]
    chat_id: Annotated[JSONValue, Field(alias="chatid")]


class CreateResponse(StatusResponse):
    """创建群聊会话的返回字段。"""

    chat_id: JSONValue = Field(None, alias="chatid", description="群聊的唯一标志")


class GetResponse(StatusResponse):
    """获取群聊会话的返回字段。"""

    chat_info: JSONValue = Field(None, description="群聊信息")


class UpdateBody(TypedDict, total=False):
    """修改群聊会话的 JSON 业务字段。"""

    chat_id: Required[Annotated[JSONValue, Field(alias="chatid")]]
    name: JSONValue
    owner: JSONValue
    add_user_list: list[JSONValue]
    del_user_list: list[JSONValue]


class SendBody(TypedDict, total=False):
    """群聊消息的顶层请求字段。"""

    chat_id: Annotated[str, Field(alias="chatid")]
    msg_type: Annotated[str, Field(alias="msgtype")]
    text: JSONObject
    image: JSONObject
    voice: JSONObject
    video: JSONObject
    file: JSONObject
    text_card: Annotated[JSONObject, Field(alias="textcard")]
    news: JSONObject
    mp_news: Annotated[JSONObject, Field(alias="mpnews")]
    markdown: JSONObject
    safe: int
