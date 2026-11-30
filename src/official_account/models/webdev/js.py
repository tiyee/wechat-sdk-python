from typing import Literal, Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetTicketParams(BaseRequest):
    type: Literal["jsapi", "wx_card"] = Field(
        "jsapi", description="ticket 类型，jsapi 为 js-sdk 凭证"
    )


class GetTicketResponse(BaseResponse):
    ticket: Optional[str] = Field(None, description="临时票据")
    expires_in: Optional[int] = Field(None, description="有效期（秒）")
