from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse


class UploadImageMetadata(BaseRequest):
    filename: str = Field(max_length=128, description="上传的图片文件名")
    sha256: str = Field(pattern="^[0-9a-f]{64}$", description="图片内容的 SHA-256 摘要")


class UploadResponse(BaseResponse):
    media_id: str = Field(max_length=512, description="媒体文件标识Id")
