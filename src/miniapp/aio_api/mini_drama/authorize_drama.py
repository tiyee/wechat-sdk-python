# Generated from src/miniapp/api/mini_drama/authorize_drama.py by tools/generate_aio_api.py.
from typing import List, Optional

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.mini_drama.authorize_drama import (
    AuthorizeDramaRequest,
    AuthorizeDramaResponse,
    DeauthorizeDramaRequest,
    DeauthorizeDramaResponse,
    GetAuthorizedObjectsRequest,
    GetAuthorizedObjectsResponse,
    GetAuthorizeObjectsRequest,
    GetAuthorizeObjectsResponse,
)


class AuthorizeDramaAPI(MiniAppAPI):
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
        """接口英文名：authorizedRama

        该接口用于增加剧目授权。

        :param drama_id: 授权的剧目ID。
        :type drama_id: List[int]
        :param authorized: 被授权方小程序id。
        :type authorized: Optional[str]
        :param authz_expire_time: 不传或者传0，表示永久有效。
        :type authz_expire_time: Optional[int]
        :param authorized_app_id: 被授权的小程序 AppID。
        :type authorized_app_id: Optional[str]
        :returns: AuthorizeDramaResponse 对象中的 result 表示剧目的授权结果。
        :rtype: AuthorizeDramaResponse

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
        """接口英文名：deauthorizeDrama

        该接口用于解除剧目授权。

        :param drama_id: 解除授权剧目ID。
        :type drama_id: List[int]
        :param authorized_app_id: 被授权方小程序id。
        :type authorized_app_id: str
        :returns: DeauthorizeDramaResponse 对象中的 result 表示剧目的解除授权结果。
        :rtype: DeauthorizeDramaResponse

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
        """接口英文名：getAuthorizeObjects

        该接口用于查询授权信息。

        :param drama_id: 查询的剧目ID。
        :type drama_id: Optional[int]
        :param authorized_app_id: 查询的被授权方小程序id。
        :type authorized_app_id: Optional[str]
        :param offset: 偏移值，分页请求用。
        :type offset: Optional[int]
        :param limit: 分页大小，默认100，最大值为1000。
        :type limit: Optional[int]
        :returns: GetAuthorizeObjectsResponse 对象，包含 total_count、objects。
        :rtype: GetAuthorizeObjectsResponse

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
