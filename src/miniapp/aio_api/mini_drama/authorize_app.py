# Generated from src/miniapp/api/mini_drama/authorize_app.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.mini_drama.authorize_app import (
    AuthorizeAppRequest,
    DeauthorizeAppRequest,
    GetAuthorizeAppsResponse,
    GetAuthorizedObjectsRequest,
    GetAuthorizedObjectsResponse,
    StatusResponse,
)


class AuthorizeAppAPI(MiniAppAPI):
    @renamed_keywords(authorized_appid="authorized_app_id")
    @validate_request
    async def authorize_app(
        self,
        authorized_app_id: str,
        *,
        authz_expire_time: Optional[int] = 0,
    ) -> StatusResponse:
        """接口英文名：authorizeApp

        该接口用于增加账号授权。

        :param authorized_app_id: 被授权方小程序id。
        :type authorized_app_id: str
        :param authz_expire_time: 不传或者传0，表示永久有效。
        :type authz_expire_time: Optional[int]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizeapp/api_authorizeapp.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizeapp/api_authorizeapp.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/authorizeapp",
            json=AuthorizeAppRequest(
                authorized_appid=authorized_app_id, authz_expire_time=authz_expire_time
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(authorized_appid="authorized_app_id")
    @validate_request
    async def deauthorize_app(self, authorized_app_id: str) -> StatusResponse:
        """接口英文名：deauthorizeApp

        该接口用于解除账号授权。

        :param authorized_app_id: 被授权方小程序id。
        :type authorized_app_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizeapp/api_deauthorizeapp.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizeapp/api_deauthorizeapp.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/deauthorizeapp",
            json=DeauthorizeAppRequest(authorized_appid=authorized_app_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_authorize_apps(self) -> GetAuthorizeAppsResponse:
        """接口英文名：getAuthorizeApps

        该接口用于查询账号授权信息。

        :returns: GetAuthorizeAppsResponse 对象中的 objects 表示授权信息。
        :rtype: GetAuthorizeAppsResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizeapp/api_getauthorizeapps.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizeapp/api_getauthorizeapps.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/getauthorizeapps",
            result_processor=response_parser(GetAuthorizeAppsResponse),
        )

    @renamed_keywords(authorizer_appid="authorizer_app_id")
    @validate_request
    async def get_authorized_objects(
        self,
        *,
        authorizer_app_id: Optional[str] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = 100,
    ) -> GetAuthorizedObjectsResponse:
        """接口英文名：getAuthorizedObjects

        该接口用于查询被授权信息。

        :param authorizer_app_id: 授权方小程序id。
        :type authorizer_app_id: Optional[str]
        :param offset: 偏移值，分页请求用。
        :type offset: Optional[int]
        :param limit: 分页大小，默认100，最大值为1000。
        :type limit: Optional[int]
        :returns: GetAuthorizedObjectsResponse 对象，包含 total_count、objects。
        :rtype: GetAuthorizedObjectsResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizeapp/api_getauthorizedobjects.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizeapp/api_getauthorizedobjects.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/getauthorizedobjects",
            json=GetAuthorizedObjectsRequest(
                authorizer_appid=authorizer_app_id, offset=offset, limit=limit
            ).to_payload(),
            result_processor=response_parser(GetAuthorizedObjectsResponse),
        )
