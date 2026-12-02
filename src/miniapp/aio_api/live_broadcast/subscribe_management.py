# Generated from src/miniapp/api/live_broadcast/subscribe_management.py by tools/generate_aio_api.py.
from typing import Any, List, Optional

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.live_broadcast.subscribe_management import (
    GetFollowersRequest,
    GetFollowersResponse,
    PushMessageRequest,
    PushMessageResponse,
)


class SubscribeManagementAPI(MiniAppAPI):
    @validate_request
    async def get_followers(
        self,
        *,
        limit: Optional[int] = 200,
        page_break: Optional[int] = None,
    ) -> GetFollowersResponse:
        """接口英文名：getFollowers

        该接口用于获取长期订阅用户。

        :param limit: 获取长期订阅用户的个数限制，默认200，最大2000。
        :type limit: Optional[int]
        :param page_break: 翻页标记，获取第一页时不带，第二页开始需带上上一页返回结果中的page_break。
        :type page_break: Optional[int]
        :returns: GetFollowersResponse 对象，包含 followers、open_id、subscribe_time、room_id 等字段。
        :rtype: GetFollowersResponse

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
        """接口英文名：pushMessage

        该接口用于发送直播开始事件。

        :param room_id: 直播开始事件的房间ID。
        :type room_id: int
        :param user_open_id: 接收该群发开播事件的订阅用户OpenId列表。
        :type user_open_id: List[Any]
        :returns: PushMessageResponse 对象中的 message_id 表示此次群发消息的标识ID，用于对应【长期订阅群发结果回调】的message_id。
        :rtype: PushMessageResponse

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
