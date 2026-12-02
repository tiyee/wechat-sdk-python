# Generated from src/official_account/api/api_manage.py by tools/generate_aio_api.py.
"""微信公众号 api_manage 接口。"""

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.official_account.aio_api._base import OfficialAccountAPI
from wechat_sdk.official_account.models.api_manage import (
    ApiQuotaResponse,
    ClearApiQuotaRequest,
    ClearQuotaByAppSecretRequest,
    ClearQuotaRequest,
    GetApiQuotaRequest,
    GetRidInfoRequest,
    RidInfoResponse,
    StatusResponse,
)


class APIManageAPI(OfficialAccountAPI):
    @validate_request
    async def clear_api_quota(self, cgi_path: str) -> StatusResponse:
        """接口英文名：clearApiQuota

        该接口用于使用 access_token 重置指定接口的每日调用次数。

        :param cgi_path: api的请求地址，cgi_path 必须以"/channels/ec/"开头，不要前缀"。
        :type cgi_path: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（可调用）、服务号（可调用）。
        指定接口清零，每账号每月 50 次。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_clearapiquota.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_clearapiquota.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/apimanage/api_clearapiquota.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/apimanage/api_clearapiquota.md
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

        该接口用于使用 access_token 重置账号的每日接口调用次数。

        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（可调用）、服务号（可调用）。
        与 clearquotabyappsecret 共享每月 10 次清零额度。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_clearquota.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_clearquota.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/apimanage/api_clearquota.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/apimanage/api_clearquota.md
        """
        return await self._arequest(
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

        该接口用于使用 AppSecret 重置账号的每日接口调用次数。

        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（可调用）、服务号（可调用）。
        按参数表以 JSON 提交 appid 和 appsecret，跳过 token 注入。与 clearquota 共享每月 10 次清零额度。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_clearquotabyappsecret.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_clearquotabyappsecret.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/apimanage/api_clearquotabyappsecret.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/apimanage/api_clearquotabyappsecret.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/clear_quota/v2",
            inject_access_token=False,
            json=ClearQuotaByAppSecretRequest(
                appid=self.client._require_credential("app_id"),
                appsecret=self.client._require_credential("secret_id"),
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_api_quota(self, cgi_path: str) -> ApiQuotaResponse:
        """接口英文名：getApiQuota

        该接口用于查询指定接口的调用额度、已用次数和频率限制。

        :param cgi_path: api的请求地址，例如"/cgi-bin/message/custom/send";不要前缀“。
        :type cgi_path: str
        :returns: ApiQuotaResponse 对象，包含 quota、rate_limit、component_rate_limit。
        :rtype: ApiQuotaResponse

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_getapiquota.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_getapiquota.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/apimanage/api_getapiquota.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/apimanage/api_getapiquota.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openapi/quota/get",
            json=GetApiQuotaRequest(cgi_path=cgi_path).to_payload(),
            result_processor=response_parser(ApiQuotaResponse),
        )

    @validate_request
    async def get_rid_info(self, rid: str) -> RidInfoResponse:
        """接口英文名：getRidInfo

        该接口用于根据错误响应中的 rid 查询请求详情，辅助排查调用失败的原因。

        :param rid: 调用接口报错返回的rid。
        :type rid: str
        :returns: RidInfoResponse 对象中的 request 表示该rid对应的请求详情。
        :rtype: RidInfoResponse

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_getridinfo.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_getridinfo.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/apimanage/api_getridinfo.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/apimanage/api_getridinfo.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openapi/rid/get",
            json=GetRidInfoRequest(rid=rid).to_payload(),
            result_processor=response_parser(RidInfoResponse),
        )
