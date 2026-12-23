"""企业微信应用群聊的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, JSONValue
from ...core.models import StatusResponse as StatusResponse


class CreateBody(TypedDict, total=False):
    """创建群聊会话的 JSON 业务字段.

    Attributes:
        name: 名称。
        owner: 所有者。
        user_list: 用户列表。协议字段为 userlist。
        chat_id: 会话 ID。协议字段为 chatid。
    """

    name: str
    owner: str
    user_list: Required[Annotated[list[str], Field(alias="userlist")]]
    chat_id: Annotated[str, Field(alias="chatid")]


class CreateResponse(StatusResponse):
    """创建群聊会话的返回字段.

    Attributes:
        chat_id: 群聊的唯一标志。协议字段为 chatid。
    """

    chat_id: JSONValue = Field(None, alias="chatid", description="群聊的唯一标志")


class GetResponse(StatusResponse):
    """获取群聊会话的返回字段.

    Attributes:
        chat_info: 群聊信息。
    """

    chat_info: JSONValue = Field(None, description="群聊信息")


class UpdateBody(TypedDict, total=False):
    """修改群聊会话的 JSON 业务字段.

    Attributes:
        chat_id: 会话 ID。协议字段为 chatid。
        name: 名称。
        owner: 所有者。
        add_user_list: 要添加的用户。
        del_user_list: 要移除的用户。
    """

    chat_id: Required[Annotated[str, Field(alias="chatid")]]
    name: str
    owner: str
    add_user_list: list[str]
    del_user_list: list[str]


class SendBody(TypedDict, total=False):
    """群聊消息的顶层请求字段.

    Attributes:
        chat_id: 会话 ID。协议字段为 chatid。
        msg_type: 消息类型。协议字段为 msgtype。
        text: 文本内容。
        image: 图片。
        voice: 语音内容。
        video: 视频内容。
        file: 文件内容。
        text_card: 文本卡片。协议字段为 textcard。
        news: 图文消息。
        mp_news: 图文消息。协议字段为 mpnews。
        markdown: Markdown 正文。
        safe: 保密设置。
    """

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
