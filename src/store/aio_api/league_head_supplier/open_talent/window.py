# Generated from src/store/api/league_head_supplier/open_talent/window.py by tools/generate_aio_api.py.
"""微信小店达人合作橱窗接口."""

from typing import Optional

from .....core.request import renamed_keywords, validate_request
from .....core.responses import response_parser
from ....models.league_head_supplier.open_talent.window import (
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
from ..._api import StoreAPI


class WindowAPI(StoreAPI):
    """微信小店达人合作橱窗接口."""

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
        """接口英文名：addwindow.

        该接口用于添加机构商品到橱窗。

        Args:
            product_id (int): 原始商品ID。
            finder_id (Optional[str]): 视频号finder_id，未填openfinderid时必填，后续废弃。
            open_finder_id (Optional[str]): 视频号openfinderid，操作达人视频号橱窗时必填，和opentalentid二选一。
            is_hide_for_window (Optional[bool]): 是否需要在个人橱窗页隐藏 (默认为false)。
            product_link (Optional[str]): 机构商品须传联盟商品链接，取对应合作商品或达人佣金计划返回的 head_supplier_item_link。
            open_talent_id (Optional[str]): 带货达人opentalentid，操作达人带货助手橱窗时必填，和openfinderid二选一。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：getwindowauth.

        该接口用于获取达人橱窗授权链接。

        Args:
            finder_id (Optional[str]): 视频号finder_id【三选一】。
            open_id (Optional[str]): 小程序用户openid，需在机构端绑定小程序【三选一】。
            talent_app_id (Optional[str]): 带货达人appid，【三选一】。

        Returns:
            GetWindowAuthResponse: 包含 auth_info、open_finder_id、open_talent_id。

        Notes:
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
        """接口英文名：getwindowauthstatus.

        该接口用于获取达人橱窗授权状态。

        Args:
            finder_id (Optional[str]): 视频号finder_id，登录视频号助手可以获取，未填openfinderid时必填，后续废弃。
            open_finder_id (Optional[str]): 视频号openfinderid，【四选一】。
            talent_app_id (Optional[str]): 带货达人appid，【四选一】。
            open_talent_id (Optional[str]): 带货达人opentalentid，【四选一】。

        Returns:
            GetWindowAuthStatusResponse: 包含 window_auth_status、open_finder_id、open_talent_id、nickname 等字段。

        Notes:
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
        """接口英文名：getwindowdetail.

        该接口用于查询橱窗上机构商品详情。

        Args:
            finder_id (Optional[str]): 视频号finder_id，未填openfinderid时必填，后续废弃。
            product_id (Optional[int]): 商品id，和product_window_id二选一，可从查询橱窗上机构商品列表接口中获取。
            open_finder_id (Optional[str]): 视频号openfinderid，操作达人视频号橱窗时必填，和opentalentid二选一。
            product_window_id (Optional[int]): 橱窗商品ID，和product_id二选一【推荐使用】，可从查询橱窗上机构商品列表接口中获取。
            open_talent_id (Optional[str]): 带货达人opentalentid，操作达人带货助手橱窗时必填，和openfinderid二选一。

        Returns:
            GetWindowDetailResponse: product_detail 表示商品所有信息。

        Notes:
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
        """接口英文名：getallwindow.

        该接口用于查询橱窗上机构商品列表。

        Args:
            offset (int): 起始位置（从0开始）。
            finder_id (Optional[str]): 视频号finder_id,未填openfinderid时必填，后续废弃。
            page_size (Optional[int]): 每页数量(默认100, 最大500)。
            need_total_num (Optional[bool]): 是否需要返回橱窗上机构商品总数，默认为false。
            open_finder_id (Optional[str]): 带货达人opentalentid，操作达人带货助手橱窗时必填，和openfinderid二选一。
            is_get_all (Optional[bool]): 是否需要查询达人所有橱窗商品，默认为false。
            open_talent_id (Optional[str]): 视频号openfinderid，操作达人视频号橱窗时必填，和opentalentid二选一。

        Returns:
            GetAllWindowResponse: 包含 list、next_offset、has_more、total_num。

        Notes:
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
        """接口英文名：removewindow.

        该接口用于从橱窗移除机构商品。

        Args:
            finder_id (Optional[str]): 视频号finder_id，未填openfinderid时必填，后续废弃。
            product_id (Optional[int]): 商品id，和product_window_id二选一，可从查询橱窗上机构商品列表接口中获取。
            open_finder_id (Optional[str]): 视频号openfinderid，操作达人视频号橱窗时必填，和opentalentid二选一。
            product_window_id (Optional[int]): 橱窗商品ID，和product_id二选一【推荐使用】，可从查询橱窗上机构商品列表接口中获取。
            open_talent_id (Optional[str]): 带货达人opentalentid，操作达人带货助手橱窗时必填，和openfinderid二选一。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
