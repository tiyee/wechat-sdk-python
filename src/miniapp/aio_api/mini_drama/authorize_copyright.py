# Generated from src/miniapp/api/mini_drama/authorize_copyright.py by tools/generate_aio_api.py.
from typing import List, Optional

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.mini_drama.authorize_copyright import (
    AuthorizeCopyrightRequest,
    AuthorizeCopyrightResponse,
    DeauthorizeCopyrightRequest,
    DeauthorizeCopyrightResponse,
    GetCopyrightAuthorizationListRequest,
    GetCopyrightAuthorizationListResponse,
    GetCopyrightAuthorizedListRequest,
    GetCopyrightAuthorizedListResponse,
)


class AuthorizeCopyrightAPI(MiniAppAPI):
    @renamed_keywords(authorized_appid="authorized_app_id")
    @validate_request
    async def authorize_copyright(
        self,
        authorization_type: int,
        *,
        authorized_app_id: Optional[str] = None,
        authorized_subject_cert_no: Optional[str] = None,
        drama_ids: Optional[List[int]] = None,
        expire_time: Optional[int] = 0,
    ) -> AuthorizeCopyrightResponse:
        """接口英文名：authorizeCopyright

        该接口用于增加版权授权。

        :param authorization_type: 授权类型：1. 授权给主体；2. 授权给小程序。
        :type authorization_type: int
        :param authorized_app_id: 被授权方小程序id，INLINECODE_2 为 2 时必填。
        :type authorized_app_id: Optional[str]
        :param authorized_subject_cert_no: 被授权方主体证件号，必须为统一社会信用代码，INLINECODE_3 为 1 时必填。
        :type authorized_subject_cert_no: Optional[str]
        :param drama_ids: 要授权的受版权保护的剧目 id，最多 100 个。
        :type drama_ids: Optional[List[int]]
        :param expire_time: 不传或者传 0，表示永久有效。
        :type expire_time: Optional[int]
        :returns: AuthorizeCopyrightResponse 对象中的 result 表示授权的结果。
        :rtype: AuthorizeCopyrightResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizecopyright/api_authorizecopyright.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizecopyright/api_authorizecopyright.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/authorizecopyright",
            json=AuthorizeCopyrightRequest(
                authorization_type=authorization_type,
                authorized_appid=authorized_app_id,
                authorized_subject_cert_no=authorized_subject_cert_no,
                drama_ids=drama_ids,
                expire_time=expire_time,
            ).to_payload(),
            result_processor=response_parser(AuthorizeCopyrightResponse),
        )

    @renamed_keywords(authorized_appid="authorized_app_id")
    @validate_request
    async def deauthorize_copyright(
        self,
        authorization_type: int,
        *,
        authorized_app_id: Optional[str] = None,
        authorized_subject_cert_no: Optional[str] = None,
        drama_ids: Optional[List[int]] = None,
    ) -> DeauthorizeCopyrightResponse:
        """接口英文名：deauthorizeCopyright

        该接口用于解除版权授权。

        :param authorization_type: 被授权方授权类型：1. 主体；2. 小程序。
        :type authorization_type: int
        :param authorized_app_id: 被授权方小程序id，INLINECODE_2 为 2 时必填。
        :type authorized_app_id: Optional[str]
        :param authorized_subject_cert_no: 被授权方主体证件号，必须为统一社会信用代码，INLINECODE_3 为 1 时必填。
        :type authorized_subject_cert_no: Optional[str]
        :param drama_ids: 要解除授权的受版权保护的剧目 id，最多 100 个。
        :type drama_ids: Optional[List[int]]
        :returns: DeauthorizeCopyrightResponse 对象中的 result 表示解除授权的结果。
        :rtype: DeauthorizeCopyrightResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizecopyright/api_deauthorizecopyright.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizecopyright/api_deauthorizecopyright.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/deauthorizecopyright",
            json=DeauthorizeCopyrightRequest(
                authorization_type=authorization_type,
                authorized_appid=authorized_app_id,
                authorized_subject_cert_no=authorized_subject_cert_no,
                drama_ids=drama_ids,
            ).to_payload(),
            result_processor=response_parser(DeauthorizeCopyrightResponse),
        )

    @renamed_keywords(authorized_appid="authorized_app_id")
    @validate_request
    async def get_copyright_authorization_list(
        self,
        *,
        authorization_type: Optional[int] = 0,
        authorized_app_id: Optional[str] = None,
        authorized_subject_cert_no: Optional[str] = None,
        drama_id: Optional[int] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = 100,
    ) -> GetCopyrightAuthorizationListResponse:
        """接口英文名：getCopyrightAuthorizationList

        该接口用于查询版权授权信息。

        :param authorization_type: 授权类型：1. 授权给主体；2. 授权给小程序。不填默认值为 0，表示查询全部。
        :type authorization_type: Optional[int]
        :param authorized_app_id: 被授权方小程序id，authorization_type 为 2 时必填。
        :type authorized_app_id: Optional[str]
        :param authorized_subject_cert_no: 被授权方主体证件号，必须为统一社会信用代码，authorization_type 为 1 时必填。
        :type authorized_subject_cert_no: Optional[str]
        :param drama_id: 授权剧目 id。
        :type drama_id: Optional[int]
        :param offset: 偏移值，分页请求用。
        :type offset: Optional[int]
        :param limit: 分页大小，默认 100，最大值为 1000。
        :type limit: Optional[int]
        :returns: GetCopyrightAuthorizationListResponse 对象，包含 list、total_count。
        :rtype: GetCopyrightAuthorizationListResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizecopyright/api_getcopyrightauthorizationlist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizecopyright/api_getcopyrightauthorizationlist.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/getcopyrightauthorizationlist",
            json=GetCopyrightAuthorizationListRequest(
                authorization_type=authorization_type,
                authorized_appid=authorized_app_id,
                authorized_subject_cert_no=authorized_subject_cert_no,
                drama_id=drama_id,
                offset=offset,
                limit=limit,
            ).to_payload(),
            result_processor=response_parser(GetCopyrightAuthorizationListResponse),
        )

    @renamed_keywords(authorizer_appid="authorizer_app_id")
    @validate_request
    async def get_copyright_authorized_list(
        self,
        *,
        authorizer_app_id: Optional[str] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = 100,
    ) -> GetCopyrightAuthorizedListResponse:
        """接口英文名：getCopyrightAuthorizedList

        该接口用于查询被版权授权信息。

        :param authorizer_app_id: 授权方小程序id，不填表示查全部。
        :type authorizer_app_id: Optional[str]
        :param offset: 偏移值，分页请求用。
        :type offset: Optional[int]
        :param limit: 分页大小，默认 100，最大值为 1000。
        :type limit: Optional[int]
        :returns: GetCopyrightAuthorizedListResponse 对象，包含 list、total_count。
        :rtype: GetCopyrightAuthorizedListResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizecopyright/api_getcopyrightauthorizedlist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizecopyright/api_getcopyrightauthorizedlist.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/getcopyrightauthorizedlist",
            json=GetCopyrightAuthorizedListRequest(
                authorizer_appid=authorizer_app_id, offset=offset, limit=limit
            ).to_payload(),
            result_processor=response_parser(GetCopyrightAuthorizedListResponse),
        )
