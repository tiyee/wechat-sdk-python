# Generated from src/store/api/league_head_supplier/open_talent/window.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.store.aio_api._api import StoreAPI
from wechat_sdk.store.models.league_head_supplier.open_talent.window import (
    AddWindowRequest,
    GetAllWindowRequest,
    GetAllWindowResponse,
    GetWindowAuthRequest,
    GetWindowAuthResponse,
    GetWindowAuthStatusRequest,
    GetWindowAuthStatusResponse,
    GetWindowDetailRequest,
    GetWindowDetailResponse,
    RemoveWindowRequest,
    StatusResponse,
)


class WindowAPI(StoreAPI):
    @renamed_keywords(openfinderid="open_finder_id", opentalentid="open_talent_id")
    @validate_request
    async def add_window(
        self,
        *,
        product_id: int,
        finder_id: Optional[str] = None,
        open_finder_id: Optional[str] = None,
        is_hide_for_window: Optional[bool] = False,
        product_link: Optional[str] = None,
        open_talent_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：addwindow

        该接口用于添加机构商品到橱窗。

        :param product_id: 原始商品ID。
        :type product_id: int
        :param finder_id: 视频号finder_id，未填openfinderid时必填，后续废弃。
        :type finder_id: Optional[str]
        :param open_finder_id: 视频号openfinderid，操作达人视频号橱窗时必填，和opentalentid二选一。
        :type open_finder_id: Optional[str]
        :param is_hide_for_window: 是否需要在个人橱窗页隐藏 (默认为false)。
        :type is_hide_for_window: Optional[bool]
        :param product_link: 机构商品须传联盟商品链接，取对应合作商品或达人佣金计划返回的 head_supplier_item_link。
        :type product_link: Optional[str]
        :param open_talent_id: 带货达人opentalentid，操作达人带货助手橱窗时必填，和openfinderid二选一。
        :type open_talent_id: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/window/api_addwindow.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/window/add",
            json=AddWindowRequest(
                finder_id=finder_id,
                product_id=product_id,
                openfinderid=open_finder_id,
                is_hide_for_window=is_hide_for_window,
                product_link=product_link,
                opentalentid=open_talent_id,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(openid="open_id", talent_appid="talent_app_id")
    @validate_request
    async def get_window_auth(
        self,
        *,
        finder_id: Optional[str] = None,
        open_id: Optional[str] = None,
        talent_app_id: Optional[str] = None,
    ) -> GetWindowAuthResponse:
        """接口英文名：getwindowauth

        该接口用于获取达人橱窗授权链接。

        :param finder_id: 视频号finder_id【三选一】。
        :type finder_id: Optional[str]
        :param open_id: 小程序用户openid，需在机构端绑定小程序【三选一】。
        :type open_id: Optional[str]
        :param talent_app_id: 带货达人appid，【三选一】。
        :type talent_app_id: Optional[str]
        :returns: GetWindowAuthResponse 对象，包含 auth_info、open_finder_id、open_talent_id。
        :rtype: GetWindowAuthResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/window/api_getwindowauth.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/windowauth/get",
            json=GetWindowAuthRequest(
                finder_id=finder_id, openid=open_id, talent_appid=talent_app_id
            ).to_payload(),
            result_processor=response_parser(GetWindowAuthResponse),
        )

    @renamed_keywords(
        openfinderid="open_finder_id",
        talent_appid="talent_app_id",
        opentalentid="open_talent_id",
    )
    @validate_request
    async def get_window_auth_status(
        self,
        *,
        finder_id: Optional[str] = None,
        open_finder_id: Optional[str] = None,
        talent_app_id: Optional[str] = None,
        open_talent_id: Optional[str] = None,
    ) -> GetWindowAuthStatusResponse:
        """接口英文名：getwindowauthstatus

        该接口用于获取达人橱窗授权状态。

        :param finder_id: 视频号finder_id，登录视频号助手可以获取，未填openfinderid时必填，后续废弃。
        :type finder_id: Optional[str]
        :param open_finder_id: 视频号openfinderid，【四选一】。
        :type open_finder_id: Optional[str]
        :param talent_app_id: 带货达人appid，【四选一】。
        :type talent_app_id: Optional[str]
        :param open_talent_id: 带货达人opentalentid，【四选一】。
        :type open_talent_id: Optional[str]
        :returns: GetWindowAuthStatusResponse 对象，包含 window_auth_status、open_finder_id、open_talent_id、nickname 等字段。
        :rtype: GetWindowAuthStatusResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/window/api_getwindowauthstatus.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/windowauth/status/get",
            json=GetWindowAuthStatusRequest(
                finder_id=finder_id,
                openfinderid=open_finder_id,
                talent_appid=talent_app_id,
                opentalentid=open_talent_id,
            ).to_payload(),
            result_processor=response_parser(GetWindowAuthStatusResponse),
        )

    @renamed_keywords(openfinderid="open_finder_id", opentalentid="open_talent_id")
    @validate_request
    async def get_window_detail(
        self,
        *,
        finder_id: Optional[str] = None,
        product_id: Optional[int] = None,
        open_finder_id: Optional[str] = None,
        product_window_id: Optional[int] = None,
        open_talent_id: Optional[str] = None,
    ) -> GetWindowDetailResponse:
        """接口英文名：getwindowdetail

        该接口用于查询橱窗上机构商品详情。

        :param finder_id: 视频号finder_id，未填openfinderid时必填，后续废弃。
        :type finder_id: Optional[str]
        :param product_id: 商品id，和product_window_id二选一，可从查询橱窗上机构商品列表接口中获取。
        :type product_id: Optional[int]
        :param open_finder_id: 视频号openfinderid，操作达人视频号橱窗时必填，和opentalentid二选一。
        :type open_finder_id: Optional[str]
        :param product_window_id: 橱窗商品ID，和product_id二选一【推荐使用】，可从查询橱窗上机构商品列表接口中获取。
        :type product_window_id: Optional[int]
        :param open_talent_id: 带货达人opentalentid，操作达人带货助手橱窗时必填，和openfinderid二选一。
        :type open_talent_id: Optional[str]
        :returns: GetWindowDetailResponse 对象中的 product_detail 表示商品所有信息。
        :rtype: GetWindowDetailResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/window/api_getwindowdetail.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/window/getdetail",
            json=GetWindowDetailRequest(
                appid=self.client.app_id,
                finder_id=finder_id,
                product_id=product_id,
                openfinderid=open_finder_id,
                product_window_id=product_window_id,
                opentalentid=open_talent_id,
            ).to_payload(),
            result_processor=response_parser(GetWindowDetailResponse),
        )

    @renamed_keywords(openfinderid="open_finder_id", opentalentid="open_talent_id")
    @validate_request
    async def get_all_window(
        self,
        *,
        offset: int,
        finder_id: Optional[str] = None,
        page_size: Optional[int] = 100,
        need_total_num: Optional[bool] = False,
        open_finder_id: Optional[str] = None,
        is_get_all: Optional[bool] = False,
        open_talent_id: Optional[str] = None,
    ) -> GetAllWindowResponse:
        """接口英文名：getallwindow

        该接口用于查询橱窗上机构商品列表。

        :param offset: 起始位置（从0开始）。
        :type offset: int
        :param finder_id: 视频号finder_id,未填openfinderid时必填，后续废弃。
        :type finder_id: Optional[str]
        :param page_size: 每页数量(默认100, 最大500)。
        :type page_size: Optional[int]
        :param need_total_num: 是否需要返回橱窗上机构商品总数，默认为false。
        :type need_total_num: Optional[bool]
        :param open_finder_id: 带货达人opentalentid，操作达人带货助手橱窗时必填，和openfinderid二选一。
        :type open_finder_id: Optional[str]
        :param is_get_all: 是否需要查询达人所有橱窗商品，默认为false。
        :type is_get_all: Optional[bool]
        :param open_talent_id: 视频号openfinderid，操作达人视频号橱窗时必填，和opentalentid二选一。
        :type open_talent_id: Optional[str]
        :returns: GetAllWindowResponse 对象，包含 list、next_offset、has_more、total_num。
        :rtype: GetAllWindowResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/window/api_getallwindow.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/window/getall",
            json=GetAllWindowRequest(
                finder_id=finder_id,
                offset=offset,
                page_size=page_size,
                need_total_num=need_total_num,
                openfinderid=open_finder_id,
                is_get_all=is_get_all,
                opentalentid=open_talent_id,
            ).to_payload(),
            result_processor=response_parser(GetAllWindowResponse),
        )

    @renamed_keywords(openfinderid="open_finder_id", opentalentid="open_talent_id")
    @validate_request
    async def remove_window(
        self,
        *,
        finder_id: Optional[str] = None,
        product_id: Optional[int] = None,
        open_finder_id: Optional[str] = None,
        product_window_id: Optional[int] = None,
        open_talent_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：removewindow

        该接口用于从橱窗移除机构商品。

        :param finder_id: 视频号finder_id，未填openfinderid时必填，后续废弃。
        :type finder_id: Optional[str]
        :param product_id: 商品id，和product_window_id二选一，可从查询橱窗上机构商品列表接口中获取。
        :type product_id: Optional[int]
        :param open_finder_id: 视频号openfinderid，操作达人视频号橱窗时必填，和opentalentid二选一。
        :type open_finder_id: Optional[str]
        :param product_window_id: 橱窗商品ID，和product_id二选一【推荐使用】，可从查询橱窗上机构商品列表接口中获取。
        :type product_window_id: Optional[int]
        :param open_talent_id: 带货达人opentalentid，操作达人带货助手橱窗时必填，和openfinderid二选一。
        :type open_talent_id: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/window/api_removewindow.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/window/remove",
            json=RemoveWindowRequest(
                finder_id=finder_id,
                product_id=product_id,
                openfinderid=open_finder_id,
                product_window_id=product_window_id,
                opentalentid=open_talent_id,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
