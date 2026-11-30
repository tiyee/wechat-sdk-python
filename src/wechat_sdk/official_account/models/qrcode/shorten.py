from typing import Annotated, Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, max_utf8_bytes
from wechat_sdk.core.models import StatusResponse as StatusResponse


class FetchShortenResponse(BaseResponse):
    long_data: Optional[str] = Field(None, description="长信息")
    create_time: Optional[int] = Field(None, description="创建的时间戳")
    expire_seconds: Optional[int] = Field(None, description="剩余的过期秒数")


class GenShortKeyResponse(BaseResponse):
    short_key: Optional[str] = Field(
        None, description="短key，15字节，base62编码(0-9/a-z/A-Z)"
    )


class FetchShortenRequest(BaseRequest):
    short_key: str = Field(description="短key。")


class GenShortKeyRequest(BaseRequest):
    long_data: Annotated[str, max_utf8_bytes(4096)] = Field(
        description="需要转换的长信息，不超过4KB。"
    )
    expire_seconds: int = Field(
        2592000,
        le=2592000,
        description="过期秒数，最大值为2592000（即30天），默认为2592000。",
    )
