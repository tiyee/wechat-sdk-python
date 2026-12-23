"""企业微信会议录制的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from .....core.models import JSONObject, JSONValue
from .....core.models import StatusResponse as StatusResponse


class DeleteBody(TypedDict, total=False):
    """删除会议录制的 JSON 业务字段.

    Attributes:
        meeting_record_id: 会议记录 ID。
        meeting_id: 会议 ID。协议字段为 meetingid。
    """

    meeting_record_id: Required[str]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class DeleteFileBody(TypedDict, total=False):
    """删除单个录制文件的 JSON 业务字段.

    Attributes:
        record_file_id: 录制文件 ID。
        meeting_id: 会议 ID。协议字段为 meetingid。
    """

    record_file_id: Required[str]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class GetFileBody(TypedDict, total=False):
    """获取单个录制文件详情的 JSON 业务字段.

    Attributes:
        record_file_id: 录制文件 ID。
        meeting_id: 会议 ID。协议字段为 meetingid。
    """

    record_file_id: Required[str]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class GetFileListBody(TypedDict, total=False):
    """获取会议录制地址的 JSON 业务字段.

    Attributes:
        meeting_record_id: 会议记录 ID。
        meeting_id: 会议 ID。协议字段为 meetingid。
    """

    meeting_record_id: Required[str]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class GetFileListResponse(StatusResponse):
    """获取会议录制地址的返回字段.

    Attributes:
        meeting_record_id: 会议录制 ID。
        meeting_id: 会议 ID。协议字段为 meetingid。
        meeting_code: 会议 code。
        title: 会议主题。
        record_files: 直播录制文件列表，详见RecordFile。
    """

    meeting_record_id: Optional[str] = Field(None, description="会议录制 ID")
    meeting_id: Optional[str] = Field(None, alias="meetingid", description="会议 ID")
    meeting_code: Optional[str] = Field(None, description="会议 code")
    title: Optional[str] = Field(None, description="会议主题")
    record_files: Optional[list[JSONObject]] = Field(
        None, description="直播录制文件列表，详见RecordFile"
    )


class GetFileResponse(StatusResponse):
    """获取单个录制文件详情的返回字段.

    Attributes:
        record_file_id: 录制文件 ID。
        meeting_id: 会议ID。协议字段为 meetingid。
        meeting_code: 入会码。
        view_address: 播放地址。
        download_address: 下载地址，默认6小时过期。
        download_address_file_type: 下载视频文件格式，例如：mp4。
        audio_address: 音频下载地址，默认6小时过期。
        audio_address_file_type: 下载音频文件格式，例如：m4a。
        meeting_summary: 会议纪要文件列表，详见Summary。
        ai_meeting_transcripts: 录制转写文件（智能优化版）列表，详见AITranscript。
        record_name: 录制文件名。
        start_time: 录制开始时间。
        end_time: 录制结束时间。
        meeting_record_name: 会议录制名。
    """

    record_file_id: Optional[str] = Field(None, description="录制文件 ID")
    meeting_id: Optional[str] = Field(None, alias="meetingid", description="会议ID")
    meeting_code: Optional[str] = Field(None, description="入会码")
    view_address: Optional[str] = Field(None, description="播放地址")
    download_address: Optional[str] = Field(None, description="下载地址，默认6小时过期")
    download_address_file_type: Optional[str] = Field(
        None, description="下载视频文件格式，例如：mp4"
    )
    audio_address: Optional[str] = Field(
        None, description="音频下载地址，默认6小时过期"
    )
    audio_address_file_type: Optional[str] = Field(
        None, description="下载音频文件格式，例如：m4a"
    )
    meeting_summary: JSONValue = Field(
        None, description="会议纪要文件列表，详见Summary"
    )
    ai_meeting_transcripts: Optional[list[JSONObject]] = Field(
        None, description="录制转写文件（智能优化版）列表，详见AITranscript"
    )
    record_name: Optional[str] = Field(None, description="录制文件名")
    start_time: JSONValue = Field(None, description="录制开始时间")
    end_time: JSONValue = Field(None, description="录制结束时间")
    meeting_record_name: Optional[str] = Field(None, description="会议录制名")


class GetStatisticsBody(TypedDict, total=False):
    """获取录制文件访问统计的 JSON 业务字段.

    Attributes:
        meeting_record_id: 会议记录 ID。
        meeting_id: 会议 ID。协议字段为 meetingid。
        start_time: 开始时间。
        end_time: 结束时间。
    """

    meeting_record_id: Required[str]
    meeting_id: Annotated[str, Field(alias="meetingid")]
    start_time: int
    end_time: int


class GetStatisticsResponse(StatusResponse):
    """获取录制文件访问统计的返回字段.

    Attributes:
        summaries: 统计结果列表，详见Summary。
    """

    summaries: JSONValue = Field(None, description="统计结果列表，详见Summary")


class ListBody(TypedDict, total=False):
    """获取会议录制列表的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        meeting_code: 会议号。
        start_time: 开始时间。
        end_time: 结束时间。
        user_id: 用户 ID。协议字段为 userid。
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    meeting_id: Annotated[str, Field(alias="meetingid")]
    meeting_code: str
    start_time: Required[int]
    end_time: Required[int]
    user_id: Annotated[str, Field(alias="userid")]
    cursor: str
    limit: int


class ListResponse(StatusResponse):
    """获取会议录制列表的返回字段.

    Attributes:
        record_meetings: 记录会议。
    """

    record_meetings: JSONValue = Field(None, description="record_meetings")


class UpdateSharingConfigBody(TypedDict, total=False):
    """修改会议录制共享设置的 JSON 业务字段.

    Attributes:
        meeting_record_id: 会议记录 ID。
        meeting_id: 会议 ID。协议字段为 meetingid。
        sharing_config: 分享配置。
    """

    meeting_record_id: Required[str]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    sharing_config: JSONObject
