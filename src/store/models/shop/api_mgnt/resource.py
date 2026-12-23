"""微信小店接口管理资源管理的数据模型."""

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
    """文件分片条目.

    Attributes:
        partnum: 分片编号。
        part_sha: 分片摘要。
    """

    partnum: Optional[JSONNumber]
    part_sha: Optional[str]


class ImgUploadParams(BaseRequest):
    """上传图片的查询参数.

    Attributes:
        upload_type: 上传方式，0 表示上传文件，1 表示提供图片链接。
        resp_type: 返回数据类型。
        height: upload_type=0时必填，图片的高，单位：像素，该参数为 URL 参数。
        width: upload_type=0时必填，图片的宽，单位：像素，该参数为 URL 参数。
    """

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
    """按使用场景上传小店图片的查询参数.

    Attributes:
        scene_type: 场景类型。
        upload_type: 上传方式，0 表示上传文件，1 表示提供图片链接。
    """

    scene_type: int = Field(description="场景类型")
    upload_type: Literal[0, 1] = Field(
        description="上传方式，0 表示上传文件，1 表示提供图片链接"
    )


class VideoUploadPartParams(BaseRequest):
    """上传视频数据分块的查询参数.

    Attributes:
        video_upload_key: 通过video_initupload接口获取。
        part_num: 块编号最大10000，从1开始。协议字段为 partnum。
    """

    video_upload_key: str = Field(
        min_length=1, description="通过video_initupload接口获取"
    )
    part_num: int = Field(
        ge=1, le=10000, alias="partnum", description="块编号最大10000，从1开始"
    )


class VideoGetPlayInfoParams(BaseRequest):
    """获取上传后的视频临时URL的查询参数.

    Attributes:
        video_upload_key: 通过video_initupload接口获取。
    """

    video_upload_key: str = Field(
        min_length=1, description="通过video_initupload接口获取"
    )


class ImgUploadPicFile(BaseResponse):
    """图片信息.

    Attributes:
        media_id: 媒体文件标识。
        pay_media_id: 支付 media_id。
        img_url: 图片 url。
    """

    media_id: Optional[str] = Field(None, description="媒体文件标识")
    pay_media_id: Optional[str] = Field(None, description="支付 media_id")
    img_url: Optional[str] = Field(None, description="图片 url")


class ImgUploadResponse(BaseResponse):
    """上传图片的响应数据.

    Attributes:
        pic_file: 图片信息。
    """

    pic_file: Optional[ImgUploadPicFile] = Field(None, description="图片信息")


class QualificationUploadData(BaseResponse):
    """文件信息.

    Attributes:
        file_id: 文件file_id。
    """

    file_id: Optional[str] = Field(None, description="文件file_id")


class QualificationUploadResponse(BaseResponse):
    """上传资质图片的响应数据.

    Attributes:
        data: 文件信息。
    """

    data: Optional[QualificationUploadData] = Field(None, description="文件信息")


class ImgUploadV2ImgInfo(BaseResponse):
    """图片信息.

    Attributes:
        img_url: 图片 url。
    """

    img_url: Optional[str] = Field(None, description="图片 url")


class ImgUploadV2Response(BaseResponse):
    """按使用场景上传小店图片的响应数据.

    Attributes:
        img_info: 图片信息。
    """

    img_info: Optional[ImgUploadV2ImgInfo] = Field(None, description="图片信息")


class VideoInitUploadData(BaseResponse):
    """接口返回的业务数据.

    Attributes:
        video_upload_key: 用于关联本次上传流程。
    """

    video_upload_key: Optional[str] = Field(None, description="用于关联本次上传流程")


class VideoInitUploadResponse(BaseResponse):
    """申请上传视频的响应数据.

    Attributes:
        data: 接口返回的业务数据。
    """

    data: Optional[VideoInitUploadData] = Field(None, description="接口返回的业务数据")


class VideoUploadPartData(BaseResponse):
    """视频上传结果的字段.

    Attributes:
        part_sha: 服务端计算的分片SHA1，需在 finishupload 时传回。
    """

    part_sha: Optional[str] = Field(
        None, description="服务端计算的分片SHA1，需在 finishupload 时传回"
    )


class VideoUploadPartResponse(BaseResponse):
    """上传视频数据分块的响应数据.

    Attributes:
        data: 视频上传结果。
    """

    data: Optional[VideoUploadPartData] = Field(None, description="视频上传结果")


class VideoGetPlayInfoData(BaseResponse):
    """视频播放信息.

    Attributes:
        url: 视频临时URL。
    """

    url: Optional[str] = Field(None, description="视频临时URL")


class VideoGetPlayInfoResponse(BaseResponse):
    """获取上传后的视频临时URL的响应数据.

    Attributes:
        data: 视频播放信息。
    """

    data: Optional[VideoGetPlayInfoData] = Field(None, description="视频播放信息")


class VideoInitUploadRequest(BaseRequest):
    """申请上传视频的请求参数.

    Attributes:
        scene_type: 上传场景类型。
        file_type: 文件类型。
        file_size: 文件大小，单位：字节。
    """

    scene_type: int = Field(description="上传场景类型。")
    file_type: str = Field(description="文件类型。")
    file_size: int = Field(description="文件大小，单位：字节。")


class VideoFinishUploadRequest(BaseRequest):
    """完成视频上传的请求参数.

    Attributes:
        video_upload_key: 通过video_initupload接口获取。
        finish_parts: 文件分片列表，按分块偏移从小到大排列，并且上传块编号连续。
    """

    video_upload_key: str = Field(description="通过video_initupload接口获取。")
    finish_parts: List[RequestObject[FinishPartsFields]] = Field(
        description="文件分片列表，按分块偏移从小到大排列，并且上传块编号连续。"
    )


class UploadImageRequest(BaseRequest):
    """上传图片的请求参数.

    Attributes:
        img_url: 待上传的图片 URL。
    """

    img_url: str = Field(description="待上传的图片 URL")
