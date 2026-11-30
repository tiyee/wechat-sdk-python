from typing import List, Optional

from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.minidrama.authorizedrama import (
    AuthorizedRamaParams,
    AuthorizedRamaResponse,
    DeauthorizeDramaRequest,
    DeauthorizeDramaResponse,
    GetAuthorizedObjectsRequest,
    GetAuthorizedObjectsResponse,
    GetAuthorizeObjectsRequest,
    GetAuthorizeObjectsResponse,
)


class AuthorizedramaAPI(MiniAppAPI):
    @validate_request
    def authorizedrama(
        self,
        drama_id: List[int],
        *,
        authorized: Optional[str] = None,
        authz_expire_time: Optional[int] = 0,
        authorized_appid: Optional[str] = None,
    ) -> AccountResponse[AuthorizedRamaResponse]:
        """接口英文名：authorizedRama

        该接口用于增加剧目授权。

        :param drama_id: 授权的剧目ID。
        :type drama_id: List[int]
        :param authorized: 被授权方小程序id。
        :type authorized: Optional[str]
        :param authz_expire_time: 不传或者传0，表示永久有效。
        :type authz_expire_time: Optional[int]
        :param authorized_appid: 被授权的小程序 AppID。
        :type authorized_appid: Optional[str]
        :returns: AuthorizedRamaResponse 对象中的 result 表示剧目的授权结果。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AuthorizedRamaResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizedrama/api_authorizedrama.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizedrama/api_authorizedrama.md
        """
        return self._request(
            "GET",
            "/wxa/sec/vod/authorizedrama",
            params=parse_query(
                AuthorizedRamaParams,
                {
                    "drama_id": drama_id,
                    "authorized": authorized,
                    "authz_expire_time": authz_expire_time,
                    "authorized_appid": authorized_appid,
                },
            ),
            allow_retry=False,
            result_processor=account_response_parser(AuthorizedRamaResponse),
        )

    @validate_request
    def deauthorizedrama(
        self, drama_id: List[int], authorized_appid: str
    ) -> AccountResponse[DeauthorizeDramaResponse]:
        """接口英文名：deauthorizeDrama

        该接口用于解除剧目授权。

        :param drama_id: 解除授权剧目ID。
        :type drama_id: List[int]
        :param authorized_appid: 被授权方小程序id。
        :type authorized_appid: str
        :returns: DeauthorizeDramaResponse 对象中的 result 表示剧目的解除授权结果。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[DeauthorizeDramaResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizedrama/api_deauthorizedrama.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizedrama/api_deauthorizedrama.md
        """
        return self._request(
            "POST",
            "/wxa/sec/vod/deauthorizedrama",
            json=DeauthorizeDramaRequest(
                drama_id=drama_id, authorized_appid=authorized_appid
            ).to_payload(),
            result_processor=account_response_parser(DeauthorizeDramaResponse),
        )

    @validate_request
    def getauthorizedobjects(
        self,
        *,
        authorizer_appid: Optional[str] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = 100,
    ) -> AccountResponse[GetAuthorizedObjectsResponse]:
        """接口英文名：getAuthorizedObjects

        该接口用于查询被授权信息。

        :param authorizer_appid: 授权方小程序id。
        :type authorizer_appid: Optional[str]
        :param offset: 偏移值，分页请求用。
        :type offset: Optional[int]
        :param limit: 分页大小，默认100，最大值为1000。
        :type limit: Optional[int]
        :returns: GetAuthorizedObjectsResponse 对象，包含 total_count、objects。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetAuthorizedObjectsResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizedrama/api_getauthorizedobjects.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizedrama/api_getauthorizedobjects.md
        """
        return self._request(
            "POST",
            "/wxa/sec/vod/getauthorizedobjects",
            json=GetAuthorizedObjectsRequest(
                authorizer_appid=authorizer_appid, offset=offset, limit=limit
            ).to_payload(),
            result_processor=account_response_parser(GetAuthorizedObjectsResponse),
        )

    @validate_request
    def getauthorizeobjects(
        self,
        *,
        drama_id: Optional[int] = None,
        authorized_appid: Optional[str] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = 100,
    ) -> AccountResponse[GetAuthorizeObjectsResponse]:
        """接口英文名：getAuthorizeObjects

        该接口用于查询授权信息。

        :param drama_id: 查询的剧目ID。
        :type drama_id: Optional[int]
        :param authorized_appid: 查询的被授权方小程序id。
        :type authorized_appid: Optional[str]
        :param offset: 偏移值，分页请求用。
        :type offset: Optional[int]
        :param limit: 分页大小，默认100，最大值为1000。
        :type limit: Optional[int]
        :returns: GetAuthorizeObjectsResponse 对象，包含 total_count、objects。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetAuthorizeObjectsResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizedrama/api_getauthorizeobjects.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/authorizedrama/api_getauthorizeobjects.md
        """
        return self._request(
            "POST",
            "/wxa/sec/vod/getauthorizeobjects",
            json=GetAuthorizeObjectsRequest(
                drama_id=drama_id,
                authorized_appid=authorized_appid,
                offset=offset,
                limit=limit,
            ).to_payload(),
            result_processor=account_response_parser(GetAuthorizeObjectsResponse),
        )
