"""企业微信文件上传的数据模型."""

from typing import Optional, Union

from pydantic import Field

from ...core.models import StatusResponse


class MediaUploadResponse(StatusResponse):
    """素材上传结果.

    Attributes:
        media_id: 上传后取得的临时素材标识。
        type: 素材类型。
        created_at: 素材上传时间戳。
    """

    media_id: str = Field(min_length=1, description="上传后取得的临时素材标识")
    type: Optional[str] = Field(None, description="素材类型")
    created_at: Optional[Union[int, str]] = Field(None, description="素材上传时间戳")
