"""微信支付代金券素材的数据模型."""

from pydantic import Field

from .....core.models import BaseResponse


class UploadImageResponse(BaseResponse):
    """图片上传（营销专用）的响应数据.

    Attributes:
        media_url: 媒体文件URL地址。
    """

    media_url: str = Field(max_length=256, description="媒体文件URL地址")
