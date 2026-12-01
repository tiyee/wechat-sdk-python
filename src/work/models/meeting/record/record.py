from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class DeleteBody(TypedDict, total=False):
    """删除会议录制的 JSON 业务字段。"""

    meeting_record_id: Required[str]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class DeleteFileBody(TypedDict, total=False):
    """删除单个录制文件的 JSON 业务字段。"""

    record_file_id: Required[str]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class GetFileBody(TypedDict, total=False):
    """获取单个录制文件详情的 JSON 业务字段。"""

    record_file_id: Required[str]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class GetFileListBody(TypedDict, total=False):
    """获取会议录制地址的 JSON 业务字段。"""

    meeting_record_id: Required[str]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class GetFileListResponse(StatusResponse):
    """获取会议录制地址的返回字段。"""

    meeting_record_id: Optional[str] = Field(None, description="会议录制 ID")
    meeting_id: Optional[str] = Field(None, alias="meetingid", description="会议 ID")
    meeting_code: Optional[str] = Field(None, description="会议 code")
    title: Optional[str] = Field(None, description="会议主题")
    record_files: Optional[list[JSONObject]] = Field(
        None, description="直播录制文件列表，详见RecordFile"
    )


class GetFileResponse(StatusResponse):
    """获取单个录制文件详情的返回字段。"""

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
    """获取录制文件访问统计的 JSON 业务字段。"""

    meeting_record_id: Required[str]
    meeting_id: Annotated[JSONValue, Field(alias="meetingid")]
    start_time: int
    end_time: int


class GetStatisticsResponse(StatusResponse):
    """获取录制文件访问统计的返回字段。"""

    summaries: JSONValue = Field(None, description="统计结果列表，详见Summary")


class ListBody(TypedDict, total=False):
    """获取会议录制列表的 JSON 业务字段。"""

    meeting_id: Annotated[str, Field(alias="meetingid")]
    meeting_code: str
    start_time: Required[int]
    end_time: Required[int]
    user_id: Annotated[str, Field(alias="userid")]
    cursor: str
    limit: int


class ListResponse(StatusResponse):
    """获取会议录制列表的返回字段。"""

    record_meetings: JSONValue = Field(None, description="record_meetings")


class UpdateSharingConfigBody(TypedDict, total=False):
    """修改会议录制共享设置的 JSON 业务字段。"""

    meeting_record_id: Required[str]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    sharing_config: JSONObject
