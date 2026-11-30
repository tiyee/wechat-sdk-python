from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.league.promoter import (
    GetPromoterListRequest,
    GetPromoterListResponse,
    GetPromoterRequest,
    GetPromoterResponse,
    GetTalentProductDataRequest,
    GetTalentProductDataResponse,
    StatusResponse,
    UpdatetalentRequest,
)


class PromoterAPI(StoreAPI):
    @validate_request
    def getpromoter(
        self,
        *,
        talent_appid: Optional[str] = None,
        talent_search_key: Optional[str] = None,
    ) -> AccountResponse[GetPromoterResponse]:
        """接口英文名：getpromoter

        该接口用于获取带货者详情信息。

        :param talent_appid: 带货者appid。
        :type talent_appid: Optional[str]
        :param talent_search_key: 带货者搜索参数，支持带货者appid和 视频号finder_id。
        :type talent_search_key: Optional[str]
        :returns: GetPromoterResponse 对象中的 talent 表示带货者信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetPromoterResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/league/promoter/api_getpromoter.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/promoter/get",
            json=GetPromoterRequest(
                talent_appid=talent_appid, talent_search_key=talent_search_key
            ).to_payload(),
            result_processor=account_response_parser(GetPromoterResponse),
        )

    @validate_request
    def getpromoterlist(
        self, *, page_size: int, page_index: Optional[int] = 1
    ) -> AccountResponse[GetPromoterListResponse]:
        """接口英文名：getpromoterlist

        该接口用于获取带货者列表。

        :param page_size: 单页带货者数（不超过20）。
        :type page_size: int
        :param page_index: 页面下标，下标从1开始，默认为1。
        :type page_index: Optional[int]
        :returns: GetPromoterListResponse 对象，包含 total_num、continue_flag、list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetPromoterListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/league/promoter/api_getpromoterlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/promoter/list/get",
            json=GetPromoterListRequest(
                page_index=page_index, page_size=page_size
            ).to_payload(),
            result_processor=account_response_parser(GetPromoterListResponse),
        )

    @validate_request
    def gettalentproductdata(
        self,
        *,
        get_data_type: int,
        page_index: int = 1,
        page_size: int,
        talent_appid: str,
    ) -> AccountResponse[GetTalentProductDataResponse]:
        """接口英文名：gettalentproductdata

        该接口用于获取带货者商品数据列表。

        :param get_data_type: 获取的商品数据类型。
        :type get_data_type: int
        :param page_index: 页面下标，下标从1开始，默认为1。
        :type page_index: int
        :param page_size: 单页带货者数（不超过20）。
        :type page_size: int
        :param talent_appid: 带货者appid。
        :type talent_appid: str
        :returns: GetTalentProductDataResponse 对象，包含 total_num、continue_flag、list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetTalentProductDataResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/league/promoter/api_gettalentproductdata.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/talent/getproductdatalist",
            json=GetTalentProductDataRequest(
                get_data_type=get_data_type,
                page_index=page_index,
                page_size=page_size,
                talent_appid=talent_appid,
            ).to_payload(),
            result_processor=account_response_parser(GetTalentProductDataResponse),
        )

    @validate_request
    def updatetalent(
        self, *, talent_appid: str, upd_talent_type: int
    ) -> StatusResponse:
        """接口英文名：updatetalent

        该接口用于编辑带货者。

        :param talent_appid: 带货者appid。
        :type talent_appid: str
        :param upd_talent_type: 编辑操作类型。
        :type upd_talent_type: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/league/promoter/api_updatetalent.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/talent/update",
            json=UpdatetalentRequest(
                talent_appid=talent_appid, upd_talent_type=upd_talent_type
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
