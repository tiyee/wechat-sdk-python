# Generated from src/official_account/api/web_dev/access.py by tools/generate_aio_api.py.
"""微信公众号 web_dev/access 接口。"""

from typing import Optional

from ....core.request import (
    parse_query,
    renamed_keywords,
    validate_request,
)
from ....core.responses import response_parser
from ...models.web_dev.access import (
    SnsAccessTokenParams,
    SnsAccessTokenResponse,
    SnsAuthParams,
    SnsRefreshTokenParams,
    SnsRefreshTokenResponse,
    SnsUserInfoParams,
    SnsUserInfoResponse,
    StatusResponse,
)
from .._base import OfficialAccountAPI


class AccessAPI(OfficialAccountAPI):
    @validate_request
    async def sns_access_token(self, code: str) -> SnsAccessTokenResponse:
        """接口英文名：snsAccessToken

        该接口用于使用网页授权码换取用户的网页授权 access_token 和 OpenID。

        :param code: 填写第一步获取的 code 参数。
        :type code: str
        :returns: SnsAccessTokenResponse 对象，包含 access_token、expires_in、refresh_token、open_id 等字段。
        :rtype: SnsAccessTokenResponse

        适用账号：服务号（仅认证）。
        每个授权码只能兑换一次。客户端按 AppID 和 OpenID 保存返回的用户凭据。
        官方页面：https://developers.weixin.qq.com/doc/service/api/webdev/access/api_snsaccesstoken.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/webdev/access/api_snsaccesstoken.md
        """
        result = await self._arequest(
            "GET",
            "/sns/oauth2/access_token",
            params=parse_query(
                SnsAccessTokenParams,
                {
                    "appid": self.client._require_credential("app_id"),
                    "secret": self.client._require_credential("secret_id"),
                    "code": code,
                    "grant_type": "authorization_code",
                },
            ),
            inject_access_token=False,
            result_processor=response_parser(SnsAccessTokenResponse),
        )
        self.client._store_oauth_token(
            result.open_id, result.access_token, result.expires_in
        )
        return result

    @renamed_keywords(openid="open_id")
    @validate_request
    async def sns_auth(self, open_id: str) -> StatusResponse:
        """接口英文名：snsAuth

        该接口用于检验指定用户的网页授权 access_token 是否有效。

        :param open_id: 用户的唯一标识。
        :type open_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：服务号（仅认证）。
        使用网页授权得到的用户 access_token 和对应的 OpenID。
        官方页面：https://developers.weixin.qq.com/doc/service/api/webdev/access/api_snsauth.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/webdev/access/api_snsauth.md
        """
        return await self._arequest(
            "GET",
            "/sns/auth",
            params=parse_query(
                SnsAuthParams,
                {"access_token": self.client._oauth_token(open_id), "openid": open_id},
            ),
            inject_access_token=False,
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def sns_refresh_token(self, refresh_token: str) -> SnsRefreshTokenResponse:
        """接口英文名：snsRefreshToken

        该接口用于使用 refresh_token 刷新用户的网页授权 access_token。

        :param refresh_token: 填写通过access_token获取到的refresh_token参数。
        :type refresh_token: str
        :returns: SnsRefreshTokenResponse 对象，包含 access_token、expires_in、refresh_token、open_id 等字段。
        :rtype: SnsRefreshTokenResponse

        适用账号：服务号（仅认证）。
        使用网页授权返回的 refresh_token 刷新用户凭据。
        官方页面：https://developers.weixin.qq.com/doc/service/api/webdev/access/api_snsrefreshtoken.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/webdev/access/api_snsrefreshtoken.md
        """
        result = await self._arequest(
            "GET",
            "/sns/oauth2/refresh_token",
            params=parse_query(
                SnsRefreshTokenParams,
                {
                    "appid": self.client._require_credential("app_id"),
                    "grant_type": "refresh_token",
                    "refresh_token": refresh_token,
                },
            ),
            inject_access_token=False,
            result_processor=response_parser(SnsRefreshTokenResponse),
        )
        self.client._store_oauth_token(
            result.open_id, result.access_token, result.expires_in
        )
        return result

    @renamed_keywords(openid="open_id")
    @validate_request
    async def sns_user_info(
        self, open_id: str, *, lang: Optional[str] = None
    ) -> SnsUserInfoResponse:
        """接口英文名：snsUserInfo

        该接口用于使用网页授权 access_token 和 OpenID 获取已授权用户的资料。

        :param open_id: 用户的唯一标识。
        :type open_id: str
        :param lang: 返回国家地区语言版本，zh_CN 简体，zh_TW 繁体，en 英语。
        :type lang: Optional[str]
        :returns: SnsUserInfoResponse 对象，包含 open_id、nickname、sex、head_img_url 等字段。
        :rtype: SnsUserInfoResponse

        适用账号：服务号（仅认证）。
        使用 snsapi_userinfo 授权的用户凭据和对应的 OpenID。
        官方页面：https://developers.weixin.qq.com/doc/service/api/webdev/access/api_snsuserinfo.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/webdev/access/api_snsuserinfo.md
        """
        return await self._arequest(
            "GET",
            "/sns/userinfo",
            params=parse_query(
                SnsUserInfoParams,
                {
                    "access_token": self.client._oauth_token(open_id),
                    "openid": open_id,
                    "lang": lang,
                },
            ),
            inject_access_token=False,
            result_processor=response_parser(SnsUserInfoResponse),
        )
