"""微信公众号 base 接口。"""

from typing import Optional

from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.official_account.models.base import (
    AccessTokenParams,
    AccessTokenResponse,
    CallbackCheckRequest,
    CallbackCheckResponse,
    ServerIPResponse,
    StableAccessTokenBody,
)

from ..base_api import OfficialAccountAPI


class BaseAPI(OfficialAccountAPI):
    @validate_request
    def callbackcheck(
        self, action: str, check_operator: str
    ) -> AccountResponse[CallbackCheckResponse]:
        """接口英文名：callbackCheck

        该接口用于检测微信与开发者回调服务器的网络连通性。

        :param action: 检测动作：dns(域名解析)/ping(ping检测)/all(全部)。
        :type action: str
        :param check_operator: 检测运营商：CHINANET(电信)/UNICOM(联通)/CAP(腾讯)/DEFAULT(自动)。
        :type check_operator: str
        :returns: CallbackCheckResponse 对象，包含 dns、ping。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CallbackCheckResponse]

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/base/api_callbackcheck.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/base/api_callbackcheck.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/base/api_callbackcheck.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/base/api_callbackcheck.md
        """
        return self._request(
            "POST",
            "/cgi-bin/callback/check",
            json=CallbackCheckRequest(
                action=action, check_operator=check_operator
            ).to_payload(),
            result_processor=account_response_parser(CallbackCheckResponse),
        )

    @validate_request
    def getaccesstoken(
        self,
    ) -> AccountResponse[AccessTokenResponse]:
        """接口英文名：getAccessToken

        该接口用于使用 AppID 和 AppSecret 获取调用微信服务端接口所需的全局 access_token。

        :returns: AccessTokenResponse 对象，包含调用凭据 access_token 和剩余有效期 expires_in（秒）。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AccessTokenResponse]

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/base/api_getaccesstoken.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/base/api_getaccesstoken.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/base/api_getaccesstoken.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/base/api_getaccesstoken.md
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
            result_processor=account_response_parser(AccessTokenResponse),
        )

    @validate_request
    def getapidomainip(self) -> AccountResponse[ServerIPResponse]:
        """接口英文名：getApiDomainIp

        该接口用于查询开发者服务器访问微信 API 时可能连接的 IP 地址。

        :returns: ServerIPResponse 对象中的 ip_list 表示微信服务器 IP 地址列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ServerIPResponse]

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/base/api_getapidomainip.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/base/api_getapidomainip.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/base/api_getapidomainip.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/base/api_getapidomainip.md
        """
        return self._request(
            "GET",
            "/cgi-bin/get_api_domain_ip",
            result_processor=account_response_parser(ServerIPResponse),
        )

    @validate_request
    def getcallbackip(self) -> AccountResponse[ServerIPResponse]:
        """接口英文名：getCallbackIp

        该接口用于查询微信向开发者服务器推送消息时使用的来源 IP 地址。

        :returns: ServerIPResponse 对象中的 ip_list 表示微信服务器 IP 地址列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ServerIPResponse]

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/base/api_getcallbackip.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/base/api_getcallbackip.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/base/api_getcallbackip.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/base/api_getcallbackip.md
        """
        return self._request(
            "GET",
            "/cgi-bin/getcallbackip",
            result_processor=account_response_parser(ServerIPResponse),
        )

    @validate_request
    def getstableaccesstoken(
        self, *, force_refresh: Optional[bool] = False
    ) -> AccountResponse[AccessTokenResponse]:
        """接口英文名：getStableAccessToken

        该接口用于使用 AppID 和 AppSecret 获取稳定版全局 access_token。

        :param force_refresh: 默认使用 false。
        :type force_refresh: Optional[bool]
        :returns: AccessTokenResponse 对象，包含调用凭据 access_token 和剩余有效期 expires_in（秒）。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AccessTokenResponse]

        适用账号：公众号（可调用）、服务号（可调用）。
        调用上限为每分钟 1 万次、每日 50 万次。强制刷新每天 20 次，间隔至少 30 秒。
        force_refresh=True 将主动刷新凭据，调用方负责保存与更新 token。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/base/api_getstableaccesstoken.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/base/api_getstableaccesstoken.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/base/api_getstableaccesstoken.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/base/api_getstableaccesstoken.md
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
