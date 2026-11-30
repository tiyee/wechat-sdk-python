"""微信公众号 notify/autoreplies 接口。"""

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.official_account.models.notify.autoreplies import (
    GetCurrentAutoReplyInfoResponse,
)

from ...base_api import OfficialAccountAPI


class AutorepliesAPI(OfficialAccountAPI):
    @validate_request
    def getcurrentautoreplyinfo(
        self,
    ) -> AccountResponse[GetCurrentAutoReplyInfoResponse]:
        """接口英文名：getCurrentAutoreplyInfo

        该接口用于查询关注后回复、消息回复和关键词回复的当前配置。

        :returns: GetCurrentAutoReplyInfoResponse 对象，包含 is_add_friend_reply_open、is_autoreply_open、add_friend_autoreply_info、message_default_autoreply_info 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetCurrentAutoReplyInfoResponse]

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/notify/autoreplies/api_getcurrentautoreplyinfo.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/notify/autoreplies/api_getcurrentautoreplyinfo.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/notify/autoreplies/api_getcurrentautoreplyinfo.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/autoreplies/api_getcurrentautoreplyinfo.md
        """
        return self._request(
            "GET",
            "/cgi-bin/get_current_autoreply_info",
            result_processor=account_response_parser(GetCurrentAutoReplyInfoResponse),
        )
