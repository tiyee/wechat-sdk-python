# Generated from src/miniapp/api/open_api_mgnt.py by tools/generate_aio_api.py.
from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.open_api_mgnt import (
    ApiQuotaResponse,
    CallbackCheckRequest,
    CallbackCheckResponse,
    ClearApiQuotaRequest,
    ClearQuotaByAppSecretParams,
    ClearQuotaRequest,
    GetApiQuotaRequest,
    GetRidInfoRequest,
    RidInfoResponse,
    ServerIPResponse,
    StatusResponse,
)


class OpenApiMgntAPI(MiniAppAPI):
    @validate_request
    async def callback_check(
        self, action: str, check_operator: str
    ) -> CallbackCheckResponse:
        """接口英文名：callbackCheck

        该接口用于检测微信与开发者回调服务器的网络连通性。

        :param action: 检测动作：dns(域名解析)/ping(ping检测)/all(全部)。
        :type action: str
        :param check_operator: 检测运营商：CHINANET(电信)/UNICOM(联通)/CAP(腾讯)/DEFAULT(自动)。
        :type check_operator: str
        :returns: CallbackCheckResponse 对象，包含 dns、ping。
        :rtype: CallbackCheckResponse

        适用账号：小程序、公众号、服务号、小游戏、微信小店、联盟带货机构、带货助手、小店供货商、第三方平台（使用 component_access_token）、移动应用、网站应用、视频号助手、多端应用。
        调用凭据：access_token 或 component_access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/openApi-mgnt/api_callbackcheck.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/openApi-mgnt/api_callbackcheck.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/callback/check",
            json=CallbackCheckRequest(
                action=action, check_operator=check_operator
            ).to_payload(),
            result_processor=response_parser(CallbackCheckResponse),
        )

    @validate_request
    async def clear_api_quota(self, cgi_path: str) -> StatusResponse:
        """接口英文名：clearApiQuota

        该接口用于重置指定API调用次数。

        :param cgi_path: api的请求地址，cgi_path 必须以"/channels/ec/"开头，不要前缀"。
        :type cgi_path: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序、公众号、服务号、小游戏、微信小店、联盟带货机构、带货助手、小店供货商、第三方平台（使用 component_access_token）、移动应用、网站应用、视频号助手、多端应用。
        调用凭据：access_token 或 component_access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/openApi-mgnt/api_clearapiquota.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/openApi-mgnt/api_clearapiquota.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openapi/quota/clear",
            json=ClearApiQuotaRequest(cgi_path=cgi_path).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def clear_quota(self) -> StatusResponse:
        """接口英文名：clearQuota

        该接口用于重置API调用次数。

        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序、公众号、服务号、小游戏、微信小店、联盟带货机构、带货助手、小店供货商、第三方平台（使用 component_access_token）、移动应用、网站应用、视频号助手、多端应用。
        调用凭据：access_token 或 component_access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/openApi-mgnt/api_clearquota.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/openApi-mgnt/api_clearquota.md
        """
        return await self._encryptable_request(
            "POST",
            "/cgi-bin/clear_quota",
            json=ClearQuotaRequest(
                appid=self.client._require_credential("app_id")
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def clear_quota_by_app_secret(
        self,
    ) -> StatusResponse:
        """接口英文名：clearQuotaByAppSecret

        该接口用于使用AppSecret重置API调用次数。

        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序、公众号、服务号、小游戏、微信小店、联盟带货机构、带货助手、小店供货商、移动应用、网站应用、视频号助手、多端应用。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/openApi-mgnt/api_clearquotabyappsecret.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/openApi-mgnt/api_clearquotabyappsecret.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/clear_quota/v2",
            params=parse_query(
                ClearQuotaByAppSecretParams,
                {
                    "appid": self.client._require_credential("app_id"),
                    "appsecret": self.client._require_credential("secret_id"),
                },
            ),
            inject_access_token=False,
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_api_domain_ip(self) -> ServerIPResponse:
        """接口英文名：getApiDomainIp

        该接口用于获取微信API服务器IP。

        :returns: ServerIPResponse 对象中的 ip_list 表示微信服务器 IP 地址列表。
        :rtype: ServerIPResponse

        适用账号：小程序、公众号、服务号、小游戏、微信小店、联盟带货机构、带货助手、小店供货商、第三方平台（使用 component_access_token）、移动应用、网站应用、视频号助手、多端应用。
        调用凭据：access_token 或 component_access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/openApi-mgnt/api_getapidomainip.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/openApi-mgnt/api_getapidomainip.md
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/get_api_domain_ip",
            result_processor=response_parser(ServerIPResponse),
        )

    @validate_request
    async def get_api_quota(self, cgi_path: str) -> ApiQuotaResponse:
        """接口英文名：getApiQuota

        该接口用于查询API调用额度。

        :param cgi_path: api的请求地址，例如"/cgi-bin/message/custom/send";不要前缀“。
        :type cgi_path: str
        :returns: ApiQuotaResponse 对象，包含 quota、rate_limit、component_rate_limit。
        :rtype: ApiQuotaResponse

        适用账号：小程序、公众号、服务号、小游戏、微信小店、联盟带货机构、带货助手、小店供货商、第三方平台（使用 component_access_token）、移动应用、网站应用、视频号助手、多端应用。
        调用凭据：access_token 或 component_access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/openApi-mgnt/api_getapiquota.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/openApi-mgnt/api_getapiquota.md
        """
        return await self._encryptable_request(
            "POST",
            "/cgi-bin/openapi/quota/get",
            json=GetApiQuotaRequest(cgi_path=cgi_path).to_payload(),
            result_processor=response_parser(ApiQuotaResponse),
        )

    @validate_request
    async def get_callback_ip(self) -> ServerIPResponse:
        """接口英文名：getCallbackIp

        该接口用于获取微信推送服务器IP。

        :returns: ServerIPResponse 对象中的 ip_list 表示微信服务器 IP 地址列表。
        :rtype: ServerIPResponse

        适用账号：小程序、公众号、服务号、小游戏、微信小店、联盟带货机构、带货助手、小店供货商、第三方平台（使用 component_access_token）、移动应用、网站应用、视频号助手、多端应用。
        调用凭据：access_token 或 component_access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/openApi-mgnt/api_getcallbackip.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/openApi-mgnt/api_getcallbackip.md
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/getcallbackip",
            result_processor=response_parser(ServerIPResponse),
        )

    @validate_request
    async def get_rid_info(self, rid: str) -> RidInfoResponse:
        """接口英文名：getRidInfo

        该接口用于查询rid信息。

        :param rid: 调用接口报错返回的rid。
        :type rid: str
        :returns: RidInfoResponse 对象中的 request 表示该rid对应的请求详情。
        :rtype: RidInfoResponse

        适用账号：小程序、公众号、服务号、小游戏、微信小店、联盟带货机构、带货助手、小店供货商、第三方平台（使用 component_access_token）、移动应用、网站应用、视频号助手、多端应用。
        调用凭据：access_token 或 component_access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/openApi-mgnt/api_getridinfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/openApi-mgnt/api_getridinfo.md
        """
        return await self._encryptable_request(
            "POST",
            "/cgi-bin/openapi/rid/get",
            json=GetRidInfoRequest(rid=rid).to_payload(),
            result_processor=response_parser(RidInfoResponse),
        )
