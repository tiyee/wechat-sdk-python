# Generated from src/official_account/api/web_dev/js.py by tools/generate_aio_api.py.
"""公众号网页开发 JS 接口."""

from ....core.request import (
    parse_query,
    renamed_keywords,
    validate_request,
)
from ....core.responses import response_parser
from ...models.web_dev.js import (
    GetTicketParams,
    GetTicketResponse,
)
from .._base import OfficialAccountAPI


class JSAPI(OfficialAccountAPI):
    """公众号网页开发 JS 接口."""

    @renamed_keywords(type="ticket_type")
    @validate_request
    async def get_ticket(self, *, ticket_type: str = "jsapi") -> GetTicketResponse:
        """接口英文名：getTicket.

        该接口用于获取生成微信 JS-SDK 签名所需的临时票据。

        Args:
            ticket_type (str): ticket 类型，jsapi 为 js-sdk 凭证。

        Returns:
            GetTicketResponse: 包含 ticket、expires_in。

        Notes:
            适用账号：公众号（可调用）、服务号（可调用）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/webdev/js/api_getticket.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/webdev/js/api_getticket.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/webdev/jssdk/api_getticket.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/webdev/jssdk/api_getticket.md
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/ticket/getticket",
            params=parse_query(GetTicketParams, {"type": ticket_type}),
            result_processor=response_parser(GetTicketResponse),
        )
