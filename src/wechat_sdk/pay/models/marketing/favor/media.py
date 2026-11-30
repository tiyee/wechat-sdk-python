from pydantic import Field

from wechat_sdk.core.models import BaseResponse


class UploadImageResponse(BaseResponse):
    media_url: str = Field(max_length=256, description="媒体文件URL地址")
