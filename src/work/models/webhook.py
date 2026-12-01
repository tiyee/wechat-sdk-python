from typing import Annotated

from pydantic import Field
from typing_extensions import TypedDict

from wechat_sdk.core.models import JSONObject
from wechat_sdk.core.models import StatusResponse as StatusResponse
from wechat_sdk.work.models.multipart import MediaUploadResponse as MediaUploadResponse


class SendBody(TypedDict, total=False):
    """群机器人消息的顶层请求字段。"""

    msg_type: Annotated[str, Field(alias="msgtype")]
    text: JSONObject
    markdown: JSONObject
    markdown_v2: JSONObject
    image: JSONObject
    news: JSONObject
    file: JSONObject
    voice: JSONObject
    template_card: JSONObject
