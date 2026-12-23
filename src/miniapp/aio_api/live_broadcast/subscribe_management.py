# Generated from src/miniapp/api/live_broadcast/subscribe_management.py by tools/generate_aio_api.py.
"""小程序直播订阅管理接口."""

from typing import Any, List, Optional

from ....core.request import renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.live_broadcast.subscribe_management import (
    GetFollowersRequest,
    GetFollowersResponse,
    PushMessageRequest,
    PushMessageResponse,
)
from .._base import MiniAppAPI


class SubscribeManagementAPI(MiniAppAPI):
    """小程序直播订阅管理接口."""

    @validate_request
    async def get_followers(
        self,
        *,
        limit: Optional[int] = 200,
        page_break: Optional[int] = None,
    ) -> GetFollowersResponse:
        """接口英文名：getFollowers.

        该接口用于获取长期订阅用户。

        Args:
            limit (Optional[int]): 获取长期订阅用户的个数限制，默认200，最大2000。
            page_break (Optional[int]): 翻页标记，获取第一页时不带，第二页开始需带上上一页返回结果中的page_break。

        Returns:
            GetFollowersResponse: 包含 followers、open_id、subscribe_time、room_id 等字段。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/subscribe-management/api_getfollowers.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/subscribe-management/api_getfollowers.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/get_wxa_followers",
            json=GetFollowersRequest(limit=limit, page_break=page_break).to_payload(),
            result_processor=response_parser(GetFollowersResponse),
        )

    @renamed_keywords(user_openid="user_open_id")
    @validate_request
    async def push_message(
        self, room_id: int, user_open_id: List[Any]
    ) -> PushMessageResponse:
        """接口英文名：pushMessage.

        该接口用于发送直播开始事件。

        Args:
            room_id (int): 直播开始事件的房间ID。
            user_open_id (List[Any]): 接收该群发开播事件的订阅用户OpenId列表。

        Returns:
            PushMessageResponse: message_id 表示此次群发消息的标识ID，用于对应【长期订阅群发结果回调】的message_id。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/subscribe-management/api_pushmessage.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/subscribe-management/api_pushmessage.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/push_message",
            json=PushMessageRequest(
                room_id=room_id, user_openid=user_open_id
            ).to_payload(),
            result_processor=response_parser(PushMessageResponse),
        )
