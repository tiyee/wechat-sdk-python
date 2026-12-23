# Generated from src/store/api/shop/wxa_member/wxa.py by tools/generate_aio_api.py.
"""微信小店小程序会员接口."""

from .....core.request import JSON, renamed_keywords, validate_request
from .....core.responses import response_parser
from ....models.shop.wxa_member.wxa import (
    StatusResponse,
    V3WxaAddUserInfoRequest,
    V3WxaDelUserInfoRequest,
    V3WxaGetShopListResponse,
    V3WxaGetUserInfoRequest,
    V3WxaGetUserInfoResponse,
    V3WxaGetUserListRequest,
    V3WxaGetUserListResponse,
    V3WxaUpdateUserInfoRequest,
)
from ..._api import StoreAPI


class WxaAPI(StoreAPI):
    """微信小店小程序会员接口."""

    @renamed_keywords(wxa_openid="wxa_open_id")
    @validate_request
    async def v3_wxa_add_user_info(
        self, *, session_id: str, wxa_open_id: str, info: JSON
    ) -> StatusResponse:
        """接口英文名：v3_wxa_adduserinfo.

        该接口用于新增小程序会员信息。

        Args:
            session_id (str): 用户操作的会话 id，由小店传递给小程序，有效期 10 分钟。
            wxa_open_id (str): 小程序用户 openid。
            info (JSON): 小程序会员信息。

                - identity（str，小程序定义的用户会员身份）
                - outer_userid（str，小程序定义的用户会员 id）

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_adduserinfo.md
        """
        return await self._arequest(
            "POST",
            "/wxa/vip/user/info/add",
            json=V3WxaAddUserInfoRequest(
                session_id=session_id, wxa_openid=wxa_open_id, info=info
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(wxa_openid="wxa_open_id")
    @validate_request
    async def v3_wxa_update_user_info(
        self, *, wxa_open_id: str, info: JSON
    ) -> StatusResponse:
        """接口英文名：v3_wxa_updateuserinfo.

        该接口用于更新小程序会员信息。

        Args:
            wxa_open_id (str): 小程序用户 openid。
            info (JSON): 小程序会员信息。

                - identity（str，小程序定义的用户会员身份）
                - outer_userid（str，小程序定义的用户会员 id）

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_updateuserinfo.md
        """
        return await self._arequest(
            "POST",
            "/wxa/vip/user/info/update",
            json=V3WxaUpdateUserInfoRequest(
                wxa_openid=wxa_open_id, info=info
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(wxa_openid="wxa_open_id")
    @validate_request
    async def v3_wxa_get_user_info(
        self, *, wxa_open_id: str
    ) -> V3WxaGetUserInfoResponse:
        """接口英文名：v3_wxa_getuserinfo.

        该接口用于获取小程序会员信息。

        Args:
            wxa_open_id (str): 小程序用户 openid。

        Returns:
            V3WxaGetUserInfoResponse: info 表示小程序会员信息。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_getuserinfo.md
        """
        return await self._arequest(
            "POST",
            "/wxa/vip/user/info/get",
            json=V3WxaGetUserInfoRequest(wxa_openid=wxa_open_id).to_payload(),
            result_processor=response_parser(V3WxaGetUserInfoResponse),
        )

    @validate_request
    async def v3_wxa_get_user_list(
        self, *, offset: int, limit: int
    ) -> V3WxaGetUserListResponse:
        """接口英文名：v3_wxa_getuserlist.

        该接口用于获取小程序会员列表。

        Args:
            offset (int): 偏移量。
            limit (int): 本次读取数量。

        Returns:
            V3WxaGetUserListResponse: list 表示小程序会员列表。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_getuserlist.md
        """
        return await self._arequest(
            "POST",
            "/wxa/vip/user/list/get",
            json=V3WxaGetUserListRequest(offset=offset, limit=limit).to_payload(),
            result_processor=response_parser(V3WxaGetUserListResponse),
        )

    @renamed_keywords(wxa_openid="wxa_open_id")
    @validate_request
    async def v3_wxa_del_user_info(self, *, wxa_open_id: str) -> StatusResponse:
        """接口英文名：v3_wxa_deluserinfo.

        该接口用于删除小程序会员信息。

        Args:
            wxa_open_id (str): 小程序用户 openid。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_deluserinfo.md
        """
        return await self._arequest(
            "POST",
            "/wxa/vip/user/info/delete",
            json=V3WxaDelUserInfoRequest(wxa_openid=wxa_open_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def v3_wxa_get_shop_list(self) -> V3WxaGetShopListResponse:
        """接口英文名：v3_wxa_getshoplist.

        该接口用于获取小程序已关联小店列表。

        Returns:
            V3WxaGetShopListResponse: list 表示已关联小店列表。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_getshoplist.md
        """
        return await self._arequest(
            "POST",
            "/wxa/vip/shop/list/get",
            result_processor=response_parser(V3WxaGetShopListResponse),
        )
