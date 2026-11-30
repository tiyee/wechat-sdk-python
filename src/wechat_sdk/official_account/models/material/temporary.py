from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse
from wechat_sdk.core.models.account import MediaIdParams as MediaIdParams
from wechat_sdk.core.models.account import MediaTypeParams as MediaTypeParams


class GetMediaResponse(BaseResponse):
    video_url: Optional[str] = Field(None, description="视频消息素材下载地址")


class UploadTempMediaResponse(BaseResponse):
    type: Optional[str] = Field(None, description="媒体文件类型")
    media_id: Optional[str] = Field(None, description="媒体文件标识")
    created_at: Optional[int] = Field(None, description="上传时间戳")
