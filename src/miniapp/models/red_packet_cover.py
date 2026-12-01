from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetRedPacketCoverUrlData(BaseResponse):
    url: Optional[str] = Field(
        None, description="指定用户可以领取的链接（带鉴权的链接）"
    )


class GetRedPacketCoverUrlResponse(BaseResponse):
    data: Optional[GetRedPacketCoverUrlData] = Field(
        None, description="指定用户可以领取的链接（带鉴权的链接）"
    )


class GetRedPacketCoverUrlRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="可领取用户的openid。")
    c_token: str = Field(
        alias="ctoken",
        description="在红包封面平台获取发放ctoken（需要指定可以发放的appid）。",
    )
