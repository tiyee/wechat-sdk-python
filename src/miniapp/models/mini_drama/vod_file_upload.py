from typing import List, Optional, Union

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class MediaPartInfosFields(RequestFields, total=False):
    part_number: Optional[JSONNumber]
    etag: Optional[str]


class CoverPartInfosFields(RequestFields, total=False):
    part_number: Optional[JSONNumber]
    etag: Optional[str]


class ApplyUploadResponse(BaseResponse):
    upload_id: Optional[str] = Field(None, description="本次分片上传的唯一标识")


class CommitUploadResponse(BaseResponse):
    media_id: Optional[int] = Field(None, description="媒体文件id")


class GetTaskTaskInfo(BaseResponse):
    id: Optional[int] = Field(None, description="任务id")
    task_type: Optional[int] = Field(None, description="任务类型")
    status: Optional[int] = Field(None, description="任务状态")
    err_code: Optional[Union[int, str]] = Field(
        None, alias="errcode", description="任务错误码，0表示成功，其它表示失败"
    )
    err_msg: Optional[str] = Field(None, alias="errmsg", description="任务错误原因")
    create_time: Optional[int] = Field(None, description="创建时间，时间戳")
    finish_time: Optional[int] = Field(None, description="完成时间，时间戳")
    media_id: Optional[int] = Field(None, description="媒体文件id")


class GetTaskResponse(BaseResponse):
    task_info: Optional[GetTaskTaskInfo] = Field(None, description="任务信息")


class PullUploadResponse(BaseResponse):
    task_id: Optional[int] = Field(None, description="拉取上传任务id")


class SingleFileUploadResponse(BaseResponse):
    media_id: Optional[int] = Field(None, description="媒体文件id")


class UploadPartResponse(BaseResponse):
    etag: Optional[str] = Field(None, description="根据分片内容生成的标识")


class ApplyUploadRequest(BaseRequest):
    media_name: str = Field(
        description="文件名，需按照“剧目名 - 对应剧集数”格式命名文件。"
    )
    media_type: str = Field(
        description="视频格式，支持：MP4，TS，MOV，MXF，MPG，FLV，WMV，AVI，M4V，F4V，MPEG，3GP，ASF，MKV。"
    )
    cover_type: Optional[str] = Field(
        None,
        description="封面图图片格式，支持：JPG、JPEG、PNG、BMP、TIFF、AI、CDR、EPS、TIF。",
    )
    source_context: Optional[str] = Field(
        None, description="来源上下文，会在上传完成事件中透传给开发者。"
    )


class CommitUploadRequest(BaseRequest):
    upload_id: str = Field(
        description="一次分片上传的唯一标识，由申请分片上传接口返回。"
    )
    media_part_infos: List[RequestObject[MediaPartInfosFields]] = Field(
        description="本次分片上传中媒体文件每个分片的信息。"
    )
    cover_part_infos: Optional[
        Union[
            RequestObject[CoverPartInfosFields],
            List[RequestObject[CoverPartInfosFields]],
        ]
    ] = Field(None, description="本次分片上传中封面图片文件每个分片的信息。")


class GetTaskRequest(BaseRequest):
    task_id: int = Field(description="任务id。")


class PullUploadRequest(BaseRequest):
    media_name: str = Field(
        description="文件名，需按照“剧目名 - 对应剧集数”格式命名文件。"
    )
    media_url: str = Field(description="视频 URL。")
    cover_url: Optional[str] = Field(None, description="封面图URL。")
    source_context: Optional[str] = Field(
        None, description="来源上下文，会在上传完成事件中透传给开发者。"
    )
