from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.wxamember.wxa import (
    StatusResponse,
    V3WxaAdduserinfoRequest,
    V3WxaDeluserinfoRequest,
    V3WxaGetShopListResponse,
    V3WxaGetUserInfoRequest,
    V3WxaGetUserInfoResponse,
    V3WxaGetUserListRequest,
    V3WxaGetUserListResponse,
    V3WxaUpdateuserinfoRequest,
)


class WxaAPI(StoreAPI):
    @validate_request
    def v3_wxa_adduserinfo(
        self, *, session_id: str, wxa_openid: str, info: JSON
    ) -> StatusResponse:
        """接口英文名：v3_wxa_adduserinfo

        该接口用于新增小程序会员信息。

        :param session_id: 用户操作的会话 id，由小店传递给小程序，有效期 10 分钟。
        :type session_id: str
        :param wxa_openid: 小程序用户 openid。
        :type wxa_openid: str
        :param info: 小程序会员信息。

            - identity（str，小程序定义的用户会员身份）
            - outer_userid（str，小程序定义的用户会员 id）

        :type info: JSON
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_adduserinfo.md
        """
        return self._request(
            "POST",
            "/wxa/vip/user/info/add",
            json=V3WxaAdduserinfoRequest(
                session_id=session_id, wxa_openid=wxa_openid, info=info
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def v3_wxa_updateuserinfo(self, *, wxa_openid: str, info: JSON) -> StatusResponse:
        """接口英文名：v3_wxa_updateuserinfo

        该接口用于更新小程序会员信息。

        :param wxa_openid: 小程序用户 openid。
        :type wxa_openid: str
        :param info: 小程序会员信息。

            - identity（str，小程序定义的用户会员身份）
            - outer_userid（str，小程序定义的用户会员 id）

        :type info: JSON
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_updateuserinfo.md
        """
        return self._request(
            "POST",
            "/wxa/vip/user/info/update",
            json=V3WxaUpdateuserinfoRequest(
                wxa_openid=wxa_openid, info=info
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def v3_wxa_getuserinfo(
        self, *, wxa_openid: str
    ) -> AccountResponse[V3WxaGetUserInfoResponse]:
        """接口英文名：v3_wxa_getuserinfo

        该接口用于获取小程序会员信息。

        :param wxa_openid: 小程序用户 openid。
        :type wxa_openid: str
        :returns: V3WxaGetUserInfoResponse 对象中的 info 表示小程序会员信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[V3WxaGetUserInfoResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_getuserinfo.md
        """
        return self._request(
            "POST",
            "/wxa/vip/user/info/get",
            json=V3WxaGetUserInfoRequest(wxa_openid=wxa_openid).to_payload(),
            result_processor=account_response_parser(V3WxaGetUserInfoResponse),
        )

    @validate_request
    def v3_wxa_getuserlist(
        self, *, offset: int, limit: int
    ) -> AccountResponse[V3WxaGetUserListResponse]:
        """接口英文名：v3_wxa_getuserlist

        该接口用于获取小程序会员列表。

        :param offset: 偏移量。
        :type offset: int
        :param limit: 本次读取数量。
        :type limit: int
        :returns: V3WxaGetUserListResponse 对象中的 list 表示小程序会员列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[V3WxaGetUserListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_getuserlist.md
        """
        return self._request(
            "POST",
            "/wxa/vip/user/list/get",
            json=V3WxaGetUserListRequest(offset=offset, limit=limit).to_payload(),
            result_processor=account_response_parser(V3WxaGetUserListResponse),
        )

    @validate_request
    def v3_wxa_deluserinfo(self, *, wxa_openid: str) -> StatusResponse:
        """接口英文名：v3_wxa_deluserinfo

        该接口用于删除小程序会员信息。

        :param wxa_openid: 小程序用户 openid。
        :type wxa_openid: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_deluserinfo.md
        """
        return self._request(
            "POST",
            "/wxa/vip/user/info/delete",
            json=V3WxaDeluserinfoRequest(wxa_openid=wxa_openid).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def v3_wxa_getshoplist(self) -> AccountResponse[V3WxaGetShopListResponse]:
        """接口英文名：v3_wxa_getshoplist

        该接口用于获取小程序已关联小店列表。

        :returns: V3WxaGetShopListResponse 对象中的 list 表示已关联小店列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[V3WxaGetShopListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_getshoplist.md
        """
        return self._request(
            "POST",
            "/wxa/vip/shop/list/get",
            result_processor=account_response_parser(V3WxaGetShopListResponse),
        )
