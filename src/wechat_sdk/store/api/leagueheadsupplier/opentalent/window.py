from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.leagueheadsupplier.opentalent.window import (
    AddwindowRequest,
    GetAllWindowRequest,
    GetAllWindowResponse,
    GetWindowAuthRequest,
    GetWindowAuthResponse,
    GetWindowAuthStatusRequest,
    GetWindowAuthStatusResponse,
    GetWindowDetailRequest,
    GetWindowDetailResponse,
    RemovewindowRequest,
    StatusResponse,
)


class WindowAPI(StoreAPI):
    @validate_request
    def addwindow(
        self,
        *,
        product_id: int,
        finder_id: Optional[str] = None,
        openfinderid: Optional[str] = None,
        is_hide_for_window: Optional[bool] = False,
        product_link: Optional[str] = None,
        opentalentid: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：addwindow

        该接口用于添加机构商品到橱窗。

        :param product_id: 原始商品ID。
        :type product_id: int
        :param finder_id: 视频号finder_id，未填openfinderid时必填，后续废弃。
        :type finder_id: Optional[str]
        :param openfinderid: 视频号openfinderid，操作达人视频号橱窗时必填，和opentalentid二选一。
        :type openfinderid: Optional[str]
        :param is_hide_for_window: 是否需要在个人橱窗页隐藏 (默认为false)。
        :type is_hide_for_window: Optional[bool]
        :param product_link: 机构商品须传联盟商品链接，取对应合作商品或达人佣金计划返回的 head_supplier_item_link。
        :type product_link: Optional[str]
        :param opentalentid: 带货达人opentalentid，操作达人带货助手橱窗时必填，和openfinderid二选一。
        :type opentalentid: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/window/api_addwindow.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/headsupplier/window/add",
            json=AddwindowRequest(
                finder_id=finder_id,
                product_id=product_id,
                openfinderid=openfinderid,
                is_hide_for_window=is_hide_for_window,
                product_link=product_link,
                opentalentid=opentalentid,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getwindowauth(
        self,
        *,
        finder_id: Optional[str] = None,
        openid: Optional[str] = None,
        talent_appid: Optional[str] = None,
    ) -> AccountResponse[GetWindowAuthResponse]:
        """接口英文名：getwindowauth

        该接口用于获取达人橱窗授权链接。

        :param finder_id: 视频号finder_id【三选一】。
        :type finder_id: Optional[str]
        :param openid: 小程序用户openid，需在机构端绑定小程序【三选一】。
        :type openid: Optional[str]
        :param talent_appid: 带货达人appid，【三选一】。
        :type talent_appid: Optional[str]
        :returns: GetWindowAuthResponse 对象，包含 auth_info、openfinderid、opentalentid。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetWindowAuthResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/window/api_getwindowauth.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/headsupplier/windowauth/get",
            json=GetWindowAuthRequest(
                finder_id=finder_id, openid=openid, talent_appid=talent_appid
            ).to_payload(),
            result_processor=account_response_parser(GetWindowAuthResponse),
        )

    @validate_request
    def getwindowauthstatus(
        self,
        *,
        finder_id: Optional[str] = None,
        openfinderid: Optional[str] = None,
        talent_appid: Optional[str] = None,
        opentalentid: Optional[str] = None,
    ) -> AccountResponse[GetWindowAuthStatusResponse]:
        """接口英文名：getwindowauthstatus

        该接口用于获取达人橱窗授权状态。

        :param finder_id: 视频号finder_id，登录视频号助手可以获取，未填openfinderid时必填，后续废弃。
        :type finder_id: Optional[str]
        :param openfinderid: 视频号openfinderid，【四选一】。
        :type openfinderid: Optional[str]
        :param talent_appid: 带货达人appid，【四选一】。
        :type talent_appid: Optional[str]
        :param opentalentid: 带货达人opentalentid，【四选一】。
        :type opentalentid: Optional[str]
        :returns: GetWindowAuthStatusResponse 对象，包含 window_auth_status、openfinderid、opentalentid、nickname 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetWindowAuthStatusResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/window/api_getwindowauthstatus.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/headsupplier/windowauth/status/get",
            json=GetWindowAuthStatusRequest(
                finder_id=finder_id,
                openfinderid=openfinderid,
                talent_appid=talent_appid,
                opentalentid=opentalentid,
            ).to_payload(),
            result_processor=account_response_parser(GetWindowAuthStatusResponse),
        )

    @validate_request
    def getwindowdetail(
        self,
        *,
        finder_id: Optional[str] = None,
        product_id: Optional[int] = None,
        openfinderid: Optional[str] = None,
        product_window_id: Optional[int] = None,
        opentalentid: Optional[str] = None,
    ) -> AccountResponse[GetWindowDetailResponse]:
        """接口英文名：getwindowdetail

        该接口用于查询橱窗上机构商品详情。

        :param finder_id: 视频号finder_id，未填openfinderid时必填，后续废弃。
        :type finder_id: Optional[str]
        :param product_id: 商品id，和product_window_id二选一，可从查询橱窗上机构商品列表接口中获取。
        :type product_id: Optional[int]
        :param openfinderid: 视频号openfinderid，操作达人视频号橱窗时必填，和opentalentid二选一。
        :type openfinderid: Optional[str]
        :param product_window_id: 橱窗商品ID，和product_id二选一【推荐使用】，可从查询橱窗上机构商品列表接口中获取。
        :type product_window_id: Optional[int]
        :param opentalentid: 带货达人opentalentid，操作达人带货助手橱窗时必填，和openfinderid二选一。
        :type opentalentid: Optional[str]
        :returns: GetWindowDetailResponse 对象中的 product_detail 表示商品所有信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetWindowDetailResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/window/api_getwindowdetail.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/headsupplier/window/getdetail",
            json=GetWindowDetailRequest(
                appid=self.client.app_id,
                finder_id=finder_id,
                product_id=product_id,
                openfinderid=openfinderid,
                product_window_id=product_window_id,
                opentalentid=opentalentid,
            ).to_payload(),
            result_processor=account_response_parser(GetWindowDetailResponse),
        )

    @validate_request
    def getallwindow(
        self,
        *,
        offset: int,
        finder_id: Optional[str] = None,
        page_size: Optional[int] = 100,
        need_total_num: Optional[bool] = False,
        openfinderid: Optional[str] = None,
        is_get_all: Optional[bool] = False,
        opentalentid: Optional[str] = None,
    ) -> AccountResponse[GetAllWindowResponse]:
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
        :param openfinderid: 带货达人opentalentid，操作达人带货助手橱窗时必填，和openfinderid二选一。
        :type openfinderid: Optional[str]
        :param is_get_all: 是否需要查询达人所有橱窗商品，默认为false。
        :type is_get_all: Optional[bool]
        :param opentalentid: 视频号openfinderid，操作达人视频号橱窗时必填，和opentalentid二选一。
        :type opentalentid: Optional[str]
        :returns: GetAllWindowResponse 对象，包含 list、next_offset、has_more、total_num。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetAllWindowResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/window/api_getallwindow.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/headsupplier/window/getall",
            json=GetAllWindowRequest(
                finder_id=finder_id,
                offset=offset,
                page_size=page_size,
                need_total_num=need_total_num,
                openfinderid=openfinderid,
                is_get_all=is_get_all,
                opentalentid=opentalentid,
            ).to_payload(),
            result_processor=account_response_parser(GetAllWindowResponse),
        )

    @validate_request
    def removewindow(
        self,
        *,
        finder_id: Optional[str] = None,
        product_id: Optional[int] = None,
        openfinderid: Optional[str] = None,
        product_window_id: Optional[int] = None,
        opentalentid: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：removewindow

        该接口用于从橱窗移除机构商品。

        :param finder_id: 视频号finder_id，未填openfinderid时必填，后续废弃。
        :type finder_id: Optional[str]
        :param product_id: 商品id，和product_window_id二选一，可从查询橱窗上机构商品列表接口中获取。
        :type product_id: Optional[int]
        :param openfinderid: 视频号openfinderid，操作达人视频号橱窗时必填，和opentalentid二选一。
        :type openfinderid: Optional[str]
        :param product_window_id: 橱窗商品ID，和product_id二选一【推荐使用】，可从查询橱窗上机构商品列表接口中获取。
        :type product_window_id: Optional[int]
        :param opentalentid: 带货达人opentalentid，操作达人带货助手橱窗时必填，和openfinderid二选一。
        :type opentalentid: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/window/api_removewindow.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/headsupplier/window/remove",
            json=RemovewindowRequest(
                finder_id=finder_id,
                product_id=product_id,
                openfinderid=openfinderid,
                product_window_id=product_window_id,
                opentalentid=opentalentid,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
