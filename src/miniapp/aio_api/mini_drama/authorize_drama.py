# Generated from src/miniapp/api/mini_drama/authorize_drama.py by tools/generate_aio_api.py.
"""小程序短剧授权接口."""

from typing import List, Optional

from ....core.request import renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.mini_drama.authorize_drama import (
    AuthorizeDramaRequest,
    AuthorizeDramaResponse,
    DeauthorizeDramaRequest,
    DeauthorizeDramaResponse,
    GetAuthorizedObjectsRequest,
    GetAuthorizedObjectsResponse,
    GetAuthorizeObjectsRequest,
    GetAuthorizeObjectsResponse,
)
from .._base import MiniAppAPI


class AuthorizeDramaAPI(MiniAppAPI):
    """小程序短剧授权接口."""

    @renamed_keywords(authorized_appid="authorized_app_id")
    @validate_request
    async def authorize_drama(
        self,
        drama_id: List[int],
        *,
        authorized: Optional[str] = None,
        authz_expire_time: Optional[int] = 0,
        authorized_app_id: Optional[str] = None,
    ) -> AuthorizeDramaResponse:
        """接口英文名：authorizedRama.

        该接口用于增加剧目授权。

        Args:
            drama_id (List[int]): 授权的剧目ID。
            authorized (Optional[str]): 被授权方小程序id。
            authz_expire_time (Optional[int]): 不传或者传0，表示永久有效。
            authorized_app_id (Optional[str]): 被授权的小程序 AppID。

        Returns:
            AuthorizeDramaResponse: result 表示剧目的授权结果。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizedrama/api_authorizedrama.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizedrama/api_authorizedrama.md
        """
        return await self._arequest(
            "GET",
            "/wxa/sec/vod/authorizedrama",
            json=AuthorizeDramaRequest(
                drama_id=drama_id,
                authorized=authorized,
                authz_expire_time=authz_expire_time,
                authorized_app_id=authorized_app_id,
            ).to_payload(),
            allow_retry=False,
            result_processor=response_parser(AuthorizeDramaResponse),
        )

    @renamed_keywords(authorized_appid="authorized_app_id")
    @validate_request
    async def deauthorize_drama(
        self, drama_id: List[int], authorized_app_id: str
    ) -> DeauthorizeDramaResponse:
        """接口英文名：deauthorizeDrama.

        该接口用于解除剧目授权。

        Args:
            drama_id (List[int]): 解除授权剧目ID。
            authorized_app_id (str): 被授权方小程序id。

        Returns:
            DeauthorizeDramaResponse: result 表示剧目的解除授权结果。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizedrama/api_deauthorizedrama.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizedrama/api_deauthorizedrama.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/deauthorizedrama",
            json=DeauthorizeDramaRequest(
                drama_id=drama_id, authorized_appid=authorized_app_id
            ).to_payload(),
            result_processor=response_parser(DeauthorizeDramaResponse),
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
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizedrama/api_getauthorizedobjects.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizedrama/api_getauthorizedobjects.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/getauthorizedobjects",
            json=GetAuthorizedObjectsRequest(
                authorizer_appid=authorizer_app_id, offset=offset, limit=limit
            ).to_payload(),
            result_processor=response_parser(GetAuthorizedObjectsResponse),
        )

    @renamed_keywords(authorized_appid="authorized_app_id")
    @validate_request
    async def get_authorize_objects(
        self,
        *,
        drama_id: Optional[int] = None,
        authorized_app_id: Optional[str] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = 100,
    ) -> GetAuthorizeObjectsResponse:
        """接口英文名：getAuthorizeObjects.

        该接口用于查询授权信息。

        Args:
            drama_id (Optional[int]): 查询的剧目ID。
            authorized_app_id (Optional[str]): 查询的被授权方小程序id。
            offset (Optional[int]): 偏移值，分页请求用。
            limit (Optional[int]): 分页大小，默认100，最大值为1000。

        Returns:
            GetAuthorizeObjectsResponse: 包含 total_count、objects。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizedrama/api_getauthorizeobjects.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizedrama/api_getauthorizeobjects.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/getauthorizeobjects",
            json=GetAuthorizeObjectsRequest(
                drama_id=drama_id,
                authorized_appid=authorized_app_id,
                offset=offset,
                limit=limit,
            ).to_payload(),
            result_processor=response_parser(GetAuthorizeObjectsResponse),
        )
