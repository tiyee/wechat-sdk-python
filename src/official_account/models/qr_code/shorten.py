"""公众号二维码短链接的数据模型."""

from typing import Annotated, Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse, max_utf8_bytes
from ....core.models import StatusResponse as StatusResponse


class FetchShortenResponse(BaseResponse):
    """根据短 key 取回此前托管的原始长信息的响应数据.

    Attributes:
        long_data: 长信息。
        create_time: 创建的时间戳。
        expire_seconds: 剩余的过期秒数。
    """

    long_data: Optional[str] = Field(None, description="长信息")
    create_time: Optional[int] = Field(None, description="创建的时间戳")
    expire_seconds: Optional[int] = Field(None, description="剩余的过期秒数")


class GenShortKeyResponse(BaseResponse):
    """将长信息保存到微信并生成对应的短 key的响应数据.

    Attributes:
        short_key: 短key，15字节，base62编码(0-9/a-z/A-Z)。
    """

    short_key: Optional[str] = Field(
        None, description="短key，15字节，base62编码(0-9/a-z/A-Z)"
    )


class FetchShortenRequest(BaseRequest):
    """根据短 key 取回此前托管的原始长信息的请求参数.

    Attributes:
        short_key: 短key。
    """

    short_key: str = Field(description="短key。")


class GenShortKeyRequest(BaseRequest):
    """将长信息保存到微信并生成对应的短 key的请求参数.

    Attributes:
        long_data: 需要转换的长信息，不超过4KB。
        expire_seconds: 过期秒数，最大值为2592000（即30天），默认为2592000。
    """

    long_data: Annotated[str, max_utf8_bytes(4096)] = Field(
        description="需要转换的长信息，不超过4KB。"
    )
    expire_seconds: int = Field(
        2592000,
        le=2592000,
        description="过期秒数，最大值为2592000（即30天），默认为2592000。",
    )
