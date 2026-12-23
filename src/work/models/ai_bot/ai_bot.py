"""企业微信智能机器人的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject
from ....core.models import StatusResponse as StatusResponse
from ..credentials import (
    BotTokenResponse as BotTokenResponse,
)


class GetCompatSyncResponse(StatusResponse):
    """查询群聊同步开关的返回字段.

    Attributes:
        stop_compat_from_channel: 是否停止兼容原渠道的群聊同步。
    """

    stop_compat_from_channel: Optional[bool] = Field(None, description="布尔值")


class SetCompatSyncBody(TypedDict, total=False):
    """修改群聊同步开关的 JSON 业务字段.

    Attributes:
        stop_compat_from_channel: 是否停止兼容原渠道的群聊同步。
    """

    stop_compat_from_channel: Required[bool]


class UploadMediaChunkBody(TypedDict, total=False):
    """上传分片的 JSON 业务字段.

    Attributes:
        upload_id: 上传任务 ID。
        chunk_index: 分块序号。
        base64_data: Base64 编码的数据。
    """

    upload_id: Required[str]
    chunk_index: Required[int]
    base64_data: Required[str]


class UploadMediaFinishBody(TypedDict, total=False):
    """完成上传的 JSON 业务字段.

    Attributes:
        upload_id: 上传任务 ID。
    """

    upload_id: Required[str]


class UploadMediaFinishResponse(StatusResponse):
    """完成上传的返回字段.

    Attributes:
        type: 文件类型。
        media_id: 媒体文件唯一标识，**3 天内有效**，用于发帖/评论时在 `inline_file_list` 中引用。
        created_at: 媒体文件上传时间戳。
    """

    type: Optional[str] = Field(None, description="文件类型")
    media_id: Optional[str] = Field(
        None,
        description="媒体文件唯一标识，**3 天内有效**，用于发帖/评论时在 `inline_file_list` 中引用",
    )
    created_at: Optional[int] = Field(None, description="媒体文件上传时间戳")


class UploadMediaInitBody(TypedDict, total=False):
    """上传初始化的 JSON 业务字段.

    Attributes:
        type: 类型。
        file_name: 文件名。协议字段为 filename。
        total_size: 总大小。
        total_chunks: 分块总数。
        md5: MD5 摘要。
    """

    type: Required[str]
    file_name: Required[Annotated[str, Field(alias="filename")]]
    total_size: Required[int]
    total_chunks: Required[int]
    md5: str


class UploadMediaInitResponse(StatusResponse):
    """上传初始化的返回字段.

    Attributes:
        upload_id: 本次上传操作的 ID，用于后续分片上传和完成上传。
    """

    upload_id: Optional[str] = Field(
        None, description="本次上传操作的 ID，用于后续分片上传和完成上传"
    )


class ResponseBody(TypedDict, total=False):
    """智能机器人回复消息的顶层请求字段.

    Attributes:
        msg_type: 消息类型。协议字段为 msgtype。
        markdown: Markdown 正文。
        template_card: 模板卡片。
        to_ai_assistant: 目标 AI 助手。
    """

    msg_type: Annotated[str, Field(alias="msgtype")]
    markdown: JSONObject
    template_card: JSONObject
    to_ai_assistant: JSONObject
