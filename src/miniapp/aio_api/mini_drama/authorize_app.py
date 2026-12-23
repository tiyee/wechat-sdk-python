# Generated from src/miniapp/api/mini_drama/authorize_app.py by tools/generate_aio_api.py.
"""小程序短剧应用授权接口."""

from typing import Optional

from ....core.request import renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.mini_drama.authorize_app import (
    AuthorizeAppRequest,
    DeauthorizeAppRequest,
    GetAuthorizeAppsResponse,
    GetAuthorizedObjectsRequest,
    GetAuthorizedObjectsResponse,
    StatusResponse,
)
from .._base import MiniAppAPI


class AuthorizeAppAPI(MiniAppAPI):
    """小程序短剧应用授权接口."""

    @renamed_keywords(authorized_appid="authorized_app_id")
    @validate_request
    async def authorize_app(
        self,
        authorized_app_id: str,
        *,
        authz_expire_time: Optional[int] = 0,
    ) -> StatusResponse:
        """接口英文名：authorizeApp.

        该接口用于增加账号授权。

        Args:
            authorized_app_id (str): 被授权方小程序id。
            authz_expire_time (Optional[int]): 不传或者传0，表示永久有效。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：deauthorizeApp.

        该接口用于解除账号授权。

        Args:
            authorized_app_id (str): 被授权方小程序id。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：getAuthorizeApps.

        该接口用于查询账号授权信息。

        Returns:
            GetAuthorizeAppsResponse: objects 表示授权信息。

        Notes:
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
        """接口英文名：getAuthorizedObjects.

        该接口用于查询被授权信息。

        Args:
            authorizer_app_id (Optional[str]): 授权方小程序id。
            offset (Optional[int]): 偏移值，分页请求用。
            limit (Optional[int]): 分页大小，默认100，最大值为1000。

        Returns:
            GetAuthorizedObjectsResponse: 包含 total_count、objects。

        Notes:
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
