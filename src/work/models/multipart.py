from typing import Optional, Union

from pydantic import Field

from wechat_sdk.core.models import StatusResponse


class MediaUploadResponse(StatusResponse):
    media_id: str = Field(min_length=1, description="上传后取得的临时素材标识")
    type: Optional[str] = Field(None, description="素材类型")
    created_at: Optional[Union[int, str]] = Field(None, description="素材上传时间戳")
