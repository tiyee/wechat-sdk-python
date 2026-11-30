from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseResponse


class GetTagFansData(BaseResponse):
    openid: Optional[list[str]] = Field(None, description="粉丝 openid 列表")
