from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseResponse


class GetTagFansData(BaseResponse):
    open_id: Optional[list[str]] = Field(
        None, alias="openid", description="粉丝 openid 列表"
    )
