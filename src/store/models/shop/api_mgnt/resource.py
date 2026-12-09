from typing import List, Literal, Optional

from pydantic import Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from .....core.models import StatusResponse as StatusResponse
from .....core.models.account import MediaIdParams as MediaIdParams


class FinishPartsFields(RequestFields, total=False):
    partnum: Optional[JSONNumber]
    part_sha: Optional[str]


class ImgUploadParams(BaseRequest):
    upload_type: Literal[0, 1] = Field(
        description="上传方式，0 表示上传文件，1 表示提供图片链接"
    )
    resp_type: int = Field(description="返回数据类型")
    height: Optional[int] = Field(
        None,
        gt=0,
        description="upload_type=0时必填，图片的高，单位：像素，该参数为 URL 参数",
    )
    width: Optional[int] = Field(
        None,
        gt=0,
        description="upload_type=0时必填，图片的宽，单位：像素，该参数为 URL 参数",
    )


class ImgUploadV2Params(BaseRequest):
    scene_type: int = Field(description="场景类型")
    upload_type: Literal[0, 1] = Field(
        description="上传方式，0 表示上传文件，1 表示提供图片链接"
    )


class VideoUploadPartParams(BaseRequest):
    video_upload_key: str = Field(
        min_length=1, description="通过video_initupload接口获取"
    )
    part_num: int = Field(
        ge=1, le=10000, alias="partnum", description="块编号最大10000，从1开始"
    )


class VideoGetPlayInfoParams(BaseRequest):
    video_upload_key: str = Field(
        min_length=1, description="通过video_initupload接口获取"
    )


class ImgUploadPicFile(BaseResponse):
    media_id: Optional[str] = Field(None, description="媒体文件标识")
    pay_media_id: Optional[str] = Field(None, description="支付 media_id")
    img_url: Optional[str] = Field(None, description="图片 url")


class ImgUploadResponse(BaseResponse):
    pic_file: Optional[ImgUploadPicFile] = Field(None, description="图片信息")


class QualificationUploadData(BaseResponse):
    file_id: Optional[str] = Field(None, description="文件file_id")


class QualificationUploadResponse(BaseResponse):
    data: Optional[QualificationUploadData] = Field(None, description="文件信息")


class ImgUploadV2ImgInfo(BaseResponse):
    img_url: Optional[str] = Field(None, description="图片 url")


class ImgUploadV2Response(BaseResponse):
    img_info: Optional[ImgUploadV2ImgInfo] = Field(None, description="图片信息")


class VideoInitUploadData(BaseResponse):
    video_upload_key: Optional[str] = Field(None, description="用于关联本次上传流程")


class VideoInitUploadResponse(BaseResponse):
    data: Optional[VideoInitUploadData] = Field(None, description="接口返回的业务数据")


class VideoUploadPartData(BaseResponse):
    part_sha: Optional[str] = Field(
        None, description="服务端计算的分片SHA1，需在 finishupload 时传回"
    )


class VideoUploadPartResponse(BaseResponse):
    data: Optional[VideoUploadPartData] = Field(None, description="视频上传结果")


class VideoGetPlayInfoData(BaseResponse):
    url: Optional[str] = Field(None, description="视频临时URL")


class VideoGetPlayInfoResponse(BaseResponse):
    data: Optional[VideoGetPlayInfoData] = Field(None, description="视频播放信息")


class VideoInitUploadRequest(BaseRequest):
    scene_type: int = Field(description="上传场景类型。")
    file_type: str = Field(description="文件类型。")
    file_size: int = Field(description="文件大小，单位：字节。")


class VideoFinishUploadRequest(BaseRequest):
    video_upload_key: str = Field(description="通过video_initupload接口获取。")
    finish_parts: List[RequestObject[FinishPartsFields]] = Field(
        description="文件分片列表，按分块偏移从小到大排列，并且上传块编号连续。"
    )


class UploadImageRequest(BaseRequest):
    img_url: str = Field(description="待上传的图片 URL")
