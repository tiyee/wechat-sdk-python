"""微信公众号 webdev/js 接口。"""

from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.official_account.models.webdev.js import (
    GetTicketParams,
    GetTicketResponse,
)

from ...base_api import OfficialAccountAPI


class JSAPI(OfficialAccountAPI):
    @validate_request
    def getticket(self, *, type: str = "jsapi") -> AccountResponse[GetTicketResponse]:
        """接口英文名：getTicket

        该接口用于获取生成微信 JS-SDK 签名所需的临时票据。

        :param type: ticket 类型，jsapi 为 js-sdk 凭证。
        :type type: str
        :returns: GetTicketResponse 对象，包含 ticket、expires_in。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetTicketResponse]

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/webdev/js/api_getticket.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/webdev/js/api_getticket.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/webdev/jssdk/api_getticket.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/webdev/jssdk/api_getticket.md
        """
        return self._request(
            "GET",
            "/cgi-bin/ticket/getticket",
            params=parse_query(GetTicketParams, {"type": type}),
            result_processor=account_response_parser(GetTicketResponse),
        )
