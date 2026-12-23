# Generated from src/official_account/api/notify/auto_replies.py by tools/generate_aio_api.py.
"""公众号通知自动回复接口."""

from ....core.request import validate_request
from ....core.responses import response_parser
from ...models.notify.auto_replies import (
    GetCurrentAutoReplyInfoResponse,
)
from .._base import OfficialAccountAPI


class AutoRepliesAPI(OfficialAccountAPI):
    """公众号通知自动回复接口."""

    @validate_request
    async def get_current_auto_reply_info(
        self,
    ) -> GetCurrentAutoReplyInfoResponse:
        """接口英文名：getCurrentAutoreplyInfo.

        该接口用于查询关注后回复、消息回复和关键词回复的当前配置。

        Returns:
            GetCurrentAutoReplyInfoResponse: 包含 is_add_friend_reply_open、is_auto_reply_open、add_friend_auto_reply_info、message_default_auto_reply_info 等字段。

        Notes:
            适用账号：公众号（可调用）、服务号（可调用）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/notify/autoreplies/api_getcurrentautoreplyinfo.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/notify/autoreplies/api_getcurrentautoreplyinfo.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/notify/autoreplies/api_getcurrentautoreplyinfo.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/autoreplies/api_getcurrentautoreplyinfo.md
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/get_current_autoreply_info",
            result_processor=response_parser(GetCurrentAutoReplyInfoResponse),
        )
