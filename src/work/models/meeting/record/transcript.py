"""企业微信录制转写的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from .....core.models import JSONObject, StatusResponse


class GetDetailBody(TypedDict, total=False):
    """获取录制转写详情的 JSON 业务字段.

    Attributes:
        record_file_id: 录制文件 ID。
        meeting_id: 会议 ID。协议字段为 meetingid。
        pid: 父级标识。
        limit: 每页返回数量上限。
    """

    record_file_id: Required[str]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    pid: str
    limit: int


class GetDetailResponse(StatusResponse):
    """获取录制转写详情的返回字段.

    Attributes:
        has_more: 是否还有下一页。
        transcripts: 录制转写详情，详见Detail。
    """

    has_more: Optional[bool] = Field(
        None, description="如果传入 pid 或 limit 字段，且没有一次完全返回，则为 true"
    )
    transcripts: Optional[JSONObject] = Field(
        None, description="录制转写详情，详见Detail"
    )


class GetParagraphListBody(TypedDict, total=False):
    """获取录制转写段落信息的 JSON 业务字段.

    Attributes:
        record_file_id: 录制文件 ID。
        meeting_id: 会议 ID。协议字段为 meetingid。
    """

    record_file_id: Required[str]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class GetParagraphListResponse(StatusResponse):
    """获取录制转写段落信息的返回字段.

    Attributes:
        audio_detect: 声纹识别状态。
        paragraphs: 段落列表，详见Paragraph。
    """

    audio_detect: Optional[int] = Field(None, description="声纹识别状态")
    paragraphs: Optional[list[JSONObject]] = Field(
        None, description="段落列表，详见Paragraph"
    )


class SearchBody(TypedDict, total=False):
    """获取录制转写搜索结果的 JSON 业务字段.

    Attributes:
        record_file_id: 录制文件 ID。
        meeting_id: 会议 ID。协议字段为 meetingid。
        text: 文本内容。
    """

    record_file_id: Required[str]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    text: Required[str]


class SearchResponse(StatusResponse):
    """获取录制转写搜索结果的返回字段.

    Attributes:
        hits: 搜索结果列表，详见Result。
        timelines: 搜索结果时间戳对象列表，详见TimeLine。
    """

    hits: Optional[list[JSONObject]] = Field(
        None, description="搜索结果列表，详见Result"
    )
    timelines: Optional[list[JSONObject]] = Field(
        None, description="搜索结果时间戳对象列表，详见TimeLine"
    )
