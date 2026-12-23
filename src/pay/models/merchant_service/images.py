"""微信支付商户服务图片的数据模型."""

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse


class UploadImageMetadata(BaseRequest):
    """图片上传元数据.

    Attributes:
        filename: 上传的图片文件名。
        sha256: 图片内容的 SHA-256 摘要。
    """

    filename: str = Field(max_length=128, description="上传的图片文件名")
    sha256: str = Field(pattern="^[0-9a-f]{64}$", description="图片内容的 SHA-256 摘要")


class UploadResponse(BaseResponse):
    """上传投诉反馈图片并获取媒体标识的响应数据.

    Attributes:
        media_id: 媒体文件标识Id。
    """

    media_id: str = Field(max_length=512, description="媒体文件标识Id")
