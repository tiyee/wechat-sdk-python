"""小程序红包封面的数据模型."""

from typing import Optional

from pydantic import Field

from ...core.models import BaseRequest, BaseResponse
from ...core.models import StatusResponse as StatusResponse


class GetRedPacketCoverUrlData(BaseResponse):
    """指定用户可以领取的链接的字段.

    Attributes:
        url: 指定用户可以领取的链接（带鉴权的链接）。
    """

    url: Optional[str] = Field(
        None, description="指定用户可以领取的链接（带鉴权的链接）"
    )


class GetRedPacketCoverUrlResponse(BaseResponse):
    """获取微信红包封面的响应数据.

    Attributes:
        data: 指定用户可以领取的链接（带鉴权的链接）。
    """

    data: Optional[GetRedPacketCoverUrlData] = Field(
        None, description="指定用户可以领取的链接（带鉴权的链接）"
    )


class GetRedPacketCoverUrlRequest(BaseRequest):
    """获取微信红包封面的请求参数.

    Attributes:
        open_id: 可领取用户的openid。
        c_token: 在红包封面平台获取发放ctoken（需要指定可以发放的appid）。
    """

    open_id: str = Field(alias="openid", description="可领取用户的openid。")
    c_token: str = Field(
        alias="ctoken",
        description="在红包封面平台获取发放ctoken（需要指定可以发放的appid）。",
    )
