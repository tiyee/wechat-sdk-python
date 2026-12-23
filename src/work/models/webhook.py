"""企业微信群机器人的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import TypedDict

from ...core.models import JSONObject
from ...core.models import StatusResponse as StatusResponse
from .multipart import (
    MediaUploadResponse as MediaUploadResponse,
)


class SendBody(TypedDict, total=False):
    """群机器人消息的顶层请求字段.

    Attributes:
        msg_type: 消息类型。协议字段为 msgtype。
        text: 文本内容。
        markdown: Markdown 正文。
        markdown_v2: Markdown 第二版正文。
        image: 图片。
        news: 图文消息。
        file: 文件内容。
        voice: 语音内容。
        template_card: 模板卡片。
    """

    msg_type: Annotated[str, Field(alias="msgtype")]
    text: JSONObject
    markdown: JSONObject
    markdown_v2: JSONObject
    image: JSONObject
    news: JSONObject
    file: JSONObject
    voice: JSONObject
    template_card: JSONObject
