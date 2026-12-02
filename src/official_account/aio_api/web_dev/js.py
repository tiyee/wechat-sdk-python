# Generated from src/official_account/api/web_dev/js.py by tools/generate_aio_api.py.
"""微信公众号 web_dev/js 接口。"""

from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.official_account.aio_api._base import OfficialAccountAPI
from wechat_sdk.official_account.models.web_dev.js import (
    GetTicketParams,
    GetTicketResponse,
)


class JSAPI(OfficialAccountAPI):
    @validate_request
    async def get_ticket(self, *, type: str = "jsapi") -> GetTicketResponse:
        """接口英文名：getTicket

        该接口用于获取生成微信 JS-SDK 签名所需的临时票据。

        :param type: ticket 类型，jsapi 为 js-sdk 凭证。
        :type type: str
        :returns: GetTicketResponse 对象，包含 ticket、expires_in。
        :rtype: GetTicketResponse

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/webdev/js/api_getticket.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/webdev/js/api_getticket.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/webdev/jssdk/api_getticket.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/webdev/jssdk/api_getticket.md
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/ticket/getticket",
            params=parse_query(GetTicketParams, {"type": type}),
            result_processor=response_parser(GetTicketResponse),
        )
