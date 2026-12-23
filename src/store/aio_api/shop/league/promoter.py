# Generated from src/store/api/shop/league/promoter.py by tools/generate_aio_api.py.
"""微信小店优选联盟推广员接口."""

from typing import Optional

from .....core.request import renamed_keywords, validate_request
from .....core.responses import response_parser
from ....models.shop.league.promoter import (
    GetPromoterListRequest,
    GetPromoterListResponse,
    GetPromoterRequest,
    GetPromoterResponse,
    GetTalentProductDataRequest,
    GetTalentProductDataResponse,
    StatusResponse,
    UpdateTalentRequest,
)
from ..._api import StoreAPI


class PromoterAPI(StoreAPI):
    """微信小店优选联盟推广员接口."""

    @renamed_keywords(talent_appid="talent_app_id")
    @validate_request
    async def get_promoter(
        self,
        *,
        talent_app_id: Optional[str] = None,
        talent_search_key: Optional[str] = None,
    ) -> GetPromoterResponse:
        """接口英文名：getpromoter.

        该接口用于获取带货者详情信息。

        Args:
            talent_app_id (Optional[str]): 带货者appid。
            talent_search_key (Optional[str]): 带货者搜索参数，支持带货者appid和 视频号finder_id。

        Returns:
            GetPromoterResponse: talent 表示带货者信息。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/league/promoter/api_getpromoter.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/promoter/get",
            json=GetPromoterRequest(
                talent_appid=talent_app_id, talent_search_key=talent_search_key
            ).to_payload(),
            result_processor=response_parser(GetPromoterResponse),
        )

    @validate_request
    async def get_promoter_list(
        self, *, page_size: int, page_index: Optional[int] = 1
    ) -> GetPromoterListResponse:
        """接口英文名：getpromoterlist.

        该接口用于获取带货者列表。

        Args:
            page_size (int): 单页带货者数（不超过20）。
            page_index (Optional[int]): 页面下标，下标从1开始，默认为1。

        Returns:
            GetPromoterListResponse: 包含 total_num、continue_flag、list。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/league/promoter/api_getpromoterlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/promoter/list/get",
            json=GetPromoterListRequest(
                page_index=page_index, page_size=page_size
            ).to_payload(),
            result_processor=response_parser(GetPromoterListResponse),
        )

    @renamed_keywords(talent_appid="talent_app_id")
    @validate_request
    async def get_talent_product_data(
        self,
        *,
        get_data_type: int,
        page_index: int = 1,
        page_size: int,
        talent_app_id: str,
    ) -> GetTalentProductDataResponse:
        """接口英文名：gettalentproductdata.

        该接口用于获取带货者商品数据列表。

        Args:
            get_data_type (int): 获取的商品数据类型。
            page_index (int): 页面下标，下标从1开始，默认为1。
            page_size (int): 单页带货者数（不超过20）。
            talent_app_id (str): 带货者appid。

        Returns:
            GetTalentProductDataResponse: 包含 total_num、continue_flag、list。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/league/promoter/api_gettalentproductdata.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/talent/getproductdatalist",
            json=GetTalentProductDataRequest(
                get_data_type=get_data_type,
                page_index=page_index,
                page_size=page_size,
                talent_appid=talent_app_id,
            ).to_payload(),
            result_processor=response_parser(GetTalentProductDataResponse),
        )

    @renamed_keywords(talent_appid="talent_app_id")
    @validate_request
    async def update_talent(
        self, *, talent_app_id: str, upd_talent_type: int
    ) -> StatusResponse:
        """接口英文名：updatetalent.

        该接口用于编辑带货者。

        Args:
            talent_app_id (str): 带货者appid。
            upd_talent_type (int): 编辑操作类型。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/league/promoter/api_updatetalent.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/talent/update",
            json=UpdateTalentRequest(
                talent_appid=talent_app_id, upd_talent_type=upd_talent_type
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
