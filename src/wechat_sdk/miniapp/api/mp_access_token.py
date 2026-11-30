from wechat_sdk.core.request import (
    parse_query,
    validate_request,
)
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.mp_access_token import (
    AccessTokenParams,
    AccessTokenResponse,
    StableAccessTokenBody,
)


class MpAccessTokenAPI(MiniAppAPI):
    @validate_request
    def getaccesstoken(
        self,
    ) -> AccountResponse[AccessTokenResponse]:
        """接口英文名：getAccessToken

        该接口用于获取接口调用凭据。

        :returns: AccessTokenResponse 对象，包含调用凭据 access_token 和剩余有效期 expires_in（秒）。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AccessTokenResponse]

        适用账号：小程序、公众号、服务号、小游戏、微信小店、联盟带货机构、带货助手、小店供货商、移动应用、网站应用、视频号助手、多端应用。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-access-token/api_getaccesstoken.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-access-token/api_getaccesstoken.md
        """
        return self._request(
            "GET",
            "/cgi-bin/token",
            params=parse_query(
                AccessTokenParams,
                {
                    "appid": self.client._require_credential("app_id"),
                    "secret": self.client._require_credential("secret_id"),
                    "grant_type": "client_credential",
                },
            ),
            inject_access_token=False,
            allow_retry=False,
            result_processor=account_response_parser(AccessTokenResponse),
        )

    @validate_request
    def getstableaccesstoken(
        self, *, force_refresh: bool = False
    ) -> AccountResponse[AccessTokenResponse]:
        """接口英文名：getStableAccessToken

        该接口用于获取稳定版接口调用凭据。

        :param force_refresh: 默认使用 false。
        :type force_refresh: bool
        :returns: AccessTokenResponse 对象，包含调用凭据 access_token 和剩余有效期 expires_in（秒）。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AccessTokenResponse]

        适用账号：小程序、公众号、服务号、小游戏、微信小店、联盟带货机构、带货助手、小店供货商、移动应用、网站应用、视频号助手、多端应用。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-access-token/api_getstableaccesstoken.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-access-token/api_getstableaccesstoken.md
        """
        return self._request(
            "POST",
            "/cgi-bin/stable_token",
            inject_access_token=False,
            json=StableAccessTokenBody(
                grant_type="client_credential",
                appid=self.client._require_credential("app_id"),
                secret=self.client._require_credential("secret_id"),
                force_refresh=force_refresh,
            ).to_payload(),
            result_processor=account_response_parser(AccessTokenResponse),
        )
