"""公众号临时素材的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseResponse
from ....core.models import StatusResponse as StatusResponse
from ....core.models.account import MediaIdParams as MediaIdParams
from ....core.models.account import MediaTypeParams as MediaTypeParams


class GetMediaResponse(BaseResponse):
    """下载通过微信 JS-SDK 上传的高清语音素材的响应数据.

    Attributes:
        video_url: 视频消息素材下载地址。
    """

    video_url: Optional[str] = Field(None, description="视频消息素材下载地址")


class UploadTempMediaResponse(BaseResponse):
    """上传临时多媒体素材并获取素材 ID的响应数据.

    Attributes:
        type: 媒体文件类型。
        media_id: 媒体文件标识。
        created_at: 上传时间戳。
    """

    type: Optional[str] = Field(None, description="媒体文件类型")
    media_id: Optional[str] = Field(None, description="媒体文件标识")
    created_at: Optional[int] = Field(None, description="上传时间戳")
