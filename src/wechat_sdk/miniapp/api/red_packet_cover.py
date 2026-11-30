from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.red_packet_cover import (
    GetRedPacketCoverUrlRequest,
    GetRedPacketCoverUrlResponse,
)


class RedPacketCoverAPI(MiniAppAPI):
    @validate_request
    def getredpacketcoverurl(
        self, openid: str, ctoken: str
    ) -> AccountResponse[GetRedPacketCoverUrlResponse]:
        """接口英文名：getRedPacketCoverUrl

        该接口用于获取微信红包封面。

        :param openid: 可领取用户的openid。
        :type openid: str
        :param ctoken: 在红包封面平台获取发放ctoken（需要指定可以发放的appid）。
        :type ctoken: str
        :returns: GetRedPacketCoverUrlResponse 对象，业务结果位于 data，其中的字段有 url。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetRedPacketCoverUrlResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/red-packet-cover/api_getredpacketcoverurl.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/red-packet-cover/api_getredpacketcoverurl.md
        """
        return self._request(
            "POST",
            "/redpacketcover/wxapp/cover_url/get_by_token",
            json=GetRedPacketCoverUrlRequest(openid=openid, ctoken=ctoken).to_payload(),
            result_processor=account_response_parser(GetRedPacketCoverUrlResponse),
        )
