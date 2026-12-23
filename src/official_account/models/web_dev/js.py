"""公众号网页开发 JS 接口的数据模型."""

from typing import Literal, Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse
from ....core.models import StatusResponse as StatusResponse


class GetTicketParams(BaseRequest):
    """获取生成微信 JS-SDK 签名所需的临时票据的查询参数.

    Attributes:
        type: ticket 类型，jsapi 为 js-sdk 凭证。
    """

    type: Literal["jsapi", "wx_card"] = Field(
        "jsapi", description="ticket 类型，jsapi 为 js-sdk 凭证"
    )


class GetTicketResponse(BaseResponse):
    """获取生成微信 JS-SDK 签名所需的临时票据的响应数据.

    Attributes:
        ticket: 临时票据。
        expires_in: 有效期（秒）。
    """

    ticket: Optional[str] = Field(None, description="临时票据")
    expires_in: Optional[int] = Field(None, description="有效期（秒）")
