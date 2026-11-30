from typing import Optional

from wechat_sdk.core.request import (
    parse_query,
    validate_request,
)
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models._account import (
    AccessTokenParams,
    AccessTokenResponse,
    ApiQuotaResponse,
    CallbackCheckRequest,
    CallbackCheckResponse,
    ClearApiQuotaRequest,
    ClearQuotaByAppSecretRequest,
    ClearQuotaRequest,
    GetApiQuotaRequest,
    ServerIPResponse,
    StableAccessTokenBody,
    StatusResponse,
)


class AccountAPI(StoreAPI):
    @validate_request
    def getaccesstoken(self) -> AccountResponse[AccessTokenResponse]:
        """接口英文名：getAccessToken

        该接口用于获取当前账号的接口调用凭据。

        :returns: AccessTokenResponse 对象，包含调用凭据 access_token 和剩余有效期 expires_in（秒）。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AccessTokenResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_getaccesstoken.md
        https://developers.weixin.qq.com/doc/store/talent/openapi/basics/api_getaccesstoken.md
        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_getaccesstoken.md
        https://developers.weixin.qq.com/doc/store/supplier/api/basics/api_getaccesstoken.md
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
    def getapiquota(self, *, cgi_path: str) -> AccountResponse[ApiQuotaResponse]:
        """接口英文名：getApiQuota

        该接口用于查询API调用额度。

        :param cgi_path: api的请求地址，例如"/cgi-bin/message/custom/send";不要前缀“。
        :type cgi_path: str
        :returns: ApiQuotaResponse 对象，包含 quota、rate_limit、component_rate_limit。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ApiQuotaResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_getapiquota.md
        https://developers.weixin.qq.com/doc/store/talent/openapi/basics/api_getapiquota.md
        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_getapiquota.md
        https://developers.weixin.qq.com/doc/store/supplier/api/basics/api_getapiquota.md
        """
        return self._encryptable_request(
            "POST",
            "/cgi-bin/openapi/quota/get",
            json=GetApiQuotaRequest(cgi_path=cgi_path).to_payload(),
            result_processor=account_response_parser(ApiQuotaResponse),
        )

    @validate_request
    def clearquota(self) -> StatusResponse:
        """接口英文名：clearQuota

        该接口用于重置API调用次数。

        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_clearquota.md
        https://developers.weixin.qq.com/doc/store/talent/openapi/basics/api_clearquota.md
        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_clearquota.md
        https://developers.weixin.qq.com/doc/store/supplier/api/basics/api_clearquota.md
        """
        return self._encryptable_request(
            "POST",
            "/cgi-bin/clear_quota",
            json=ClearQuotaRequest(
                appid=self.client._require_credential("app_id")
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def clearapiquota(self, *, cgi_path: str) -> StatusResponse:
        """接口英文名：clearApiQuota

        该接口用于重置指定API调用次数。

        :param cgi_path: api的请求地址，cgi_path 必须以"/channels/ec/"开头，不要前缀"。
        :type cgi_path: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_clearapiquota.md
        https://developers.weixin.qq.com/doc/store/talent/openapi/basics/api_clearapiquota.md
        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_clearapiquota.md
        https://developers.weixin.qq.com/doc/store/supplier/api/basics/api_clearapiquota.md
        """
        return self._request(
            "POST",
            "/cgi-bin/openapi/quota/clear",
            json=ClearApiQuotaRequest(cgi_path=cgi_path).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def clearquotabyappsecret(self) -> StatusResponse:
        """接口英文名：clearQuotaByAppSecret

        该接口用于使用AppSecret重置API调用次数。

        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_clearquotabyappsecret.md
        https://developers.weixin.qq.com/doc/store/talent/openapi/basics/api_clearquotabyappsecret.md
        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_clearquotabyappsecret.md
        https://developers.weixin.qq.com/doc/store/supplier/api/basics/api_clearquotabyappsecret.md
        """
        return self._request(
            "POST",
            "/cgi-bin/clear_quota/v2",
            json=ClearQuotaByAppSecretRequest(
                appid=self.client._require_credential("app_id"),
                appsecret=self.client._require_credential("secret_id"),
            ).to_payload(),
            inject_access_token=False,
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def callbackcheck(
        self, *, action: str, check_operator: str
    ) -> AccountResponse[CallbackCheckResponse]:
        """接口英文名：callbackCheck

        该接口用于检测微信与开发者回调服务器之间的网络连通性。

        :param action: 检测动作：dns(域名解析)/ping(ping检测)/all(全部)。
        :type action: str
        :param check_operator: 检测运营商：CHINANET(电信)/UNICOM(联通)/CAP(腾讯)/DEFAULT(自动)。
        :type check_operator: str
        :returns: CallbackCheckResponse 对象，包含 dns、ping。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CallbackCheckResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_callbackcheck.md
        https://developers.weixin.qq.com/doc/store/talent/openapi/basics/api_callbackcheck.md
        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_callbackcheck.md
        https://developers.weixin.qq.com/doc/store/supplier/api/basics/api_callbackcheck.md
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
    def getapidomainip(self) -> AccountResponse[ServerIPResponse]:
        """接口英文名：getApiDomainIp

        该接口用于获取微信API服务器IP。

        :returns: ServerIPResponse 对象中的 ip_list 表示微信服务器 IP 地址列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ServerIPResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_getapidomainip.md
        https://developers.weixin.qq.com/doc/store/talent/openapi/basics/api_getapidomainip.md
        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_getapidomainip.md
        https://developers.weixin.qq.com/doc/store/supplier/api/basics/api_getapidomainip.md
        """
        return self._request(
            "GET",
            "/cgi-bin/get_api_domain_ip",
            result_processor=account_response_parser(ServerIPResponse),
        )

    @validate_request
    def getcallbackip(self) -> AccountResponse[ServerIPResponse]:
        """接口英文名：getCallbackIp

        该接口用于获取微信推送服务器IP。

        :returns: ServerIPResponse 对象中的 ip_list 表示微信服务器 IP 地址列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ServerIPResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_getcallbackip.md
        https://developers.weixin.qq.com/doc/store/talent/openapi/basics/api_getcallbackip.md
        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_getcallbackip.md
        https://developers.weixin.qq.com/doc/store/supplier/api/basics/api_getcallbackip.md
        """
        return self._request(
            "GET",
            "/cgi-bin/getcallbackip",
            result_processor=account_response_parser(ServerIPResponse),
        )


class StableAccountAPI(AccountAPI):
    @validate_request
    def getstableaccesstoken(
        self, *, force_refresh: Optional[bool] = False
    ) -> AccountResponse[AccessTokenResponse]:
        """接口英文名：getStableAccessToken

        该接口用于获取当前账号的稳定版接口调用凭据。

        :param force_refresh: 默认使用 false。
        :type force_refresh: Optional[bool]
        :returns: AccessTokenResponse 对象，包含调用凭据 access_token 和剩余有效期 expires_in（秒）。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AccessTokenResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_getstableaccesstoken.md
        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_getstableaccesstoken.md
        """
        return self._request(
            "POST",
            "/cgi-bin/stable_token",
            json=StableAccessTokenBody(
                grant_type="client_credential",
                appid=self.client._require_credential("app_id"),
                secret=self.client._require_credential("secret_id"),
                force_refresh=force_refresh,
            ).to_payload(),
            inject_access_token=False,
            result_processor=account_response_parser(AccessTokenResponse),
        )
