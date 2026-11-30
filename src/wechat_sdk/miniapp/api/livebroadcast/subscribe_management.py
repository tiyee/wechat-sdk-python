from typing import Any, List, Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.livebroadcast.subscribe_management import (
    GetFollowersRequest,
    GetFollowersResponse,
    PushMessageRequest,
    PushMessageResponse,
)


class SubscribeManagementAPI(MiniAppAPI):
    @validate_request
    def getfollowers(
        self,
        *,
        limit: Optional[int] = 200,
        page_break: Optional[int] = None,
    ) -> AccountResponse[GetFollowersResponse]:
        """接口英文名：getFollowers

        该接口用于获取长期订阅用户。

        :param limit: 获取长期订阅用户的个数限制，默认200，最大2000。
        :type limit: Optional[int]
        :param page_break: 翻页标记，获取第一页时不带，第二页开始需带上上一页返回结果中的page_break。
        :type page_break: Optional[int]
        :returns: GetFollowersResponse 对象，包含 followers、openid、subscribe_time、room_id 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetFollowersResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/subscribe-management/api_getfollowers.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/subscribe-management/api_getfollowers.md
        """
        return self._request(
            "POST",
            "/wxa/business/get_wxa_followers",
            json=GetFollowersRequest(limit=limit, page_break=page_break).to_payload(),
            result_processor=account_response_parser(GetFollowersResponse),
        )

    @validate_request
    def pushmessage(
        self, room_id: int, user_openid: List[Any]
    ) -> AccountResponse[PushMessageResponse]:
        """接口英文名：pushMessage

        该接口用于发送直播开始事件。

        :param room_id: 直播开始事件的房间ID。
        :type room_id: int
        :param user_openid: 接收该群发开播事件的订阅用户OpenId列表。
        :type user_openid: List[Any]
        :returns: PushMessageResponse 对象中的 message_id 表示此次群发消息的标识ID，用于对应【长期订阅群发结果回调】的message_id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[PushMessageResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/subscribe-management/api_pushmessage.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/subscribe-management/api_pushmessage.md
        """
        return self._request(
            "POST",
            "/wxa/business/push_message",
            json=PushMessageRequest(
                room_id=room_id, user_openid=user_openid
            ).to_payload(),
            result_processor=account_response_parser(PushMessageResponse),
        )
