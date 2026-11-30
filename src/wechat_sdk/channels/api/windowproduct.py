from typing import Optional, Union

from wechat_sdk.channels.api._api import ChannelsAPI
from wechat_sdk.channels.models.windowproduct import (
    AddwindowproductRequest,
    GetWindowProductListRequest,
    GetWindowProductListResponse,
    GetWindowProductRequest,
    GetWindowProductResponse,
    OffwindowproductRequest,
    StatusResponse,
)
from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)


class WindowProductAPI(ChannelsAPI):
    @validate_request
    def addwindowproduct(
        self,
        *,
        product_id: Union[int, str],
        appid: str,
        is_hide_for_window: Optional[bool] = False,
    ) -> StatusResponse:
        """接口英文名：addwindowproduct

        该接口用于上架商品到橱窗。

        :param product_id: 橱窗商品ID。
        :type product_id: Union[int, str]
        :param appid: 商品来源店铺的appid。
        :type appid: str
        :param is_hide_for_window: 是否需要在个人橱窗页隐藏 (默认为false)。
        :type is_hide_for_window: Optional[bool]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/channels/api/channels/windowproduct/api_addwindowproduct.md
        """
        return self._request(
            "POST",
            "/channels/ec/window/product/add",
            json=AddwindowproductRequest(
                product_id=product_id,
                appid=appid,
                is_hide_for_window=is_hide_for_window,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getwindowproduct(
        self, *, product_id: str, appid: str, need_cps_product: Optional[bool] = None
    ) -> AccountResponse[GetWindowProductResponse]:
        """接口英文名：getwindowproduct

        该接口用于获取橱窗商品详情。

        :param product_id: 橱窗商品ID。
        :type product_id: str
        :param appid: 商品来源店铺的appid，need_cps_product为true时可留空, 否则必填。
        :type appid: str
        :param need_cps_product: 是否查询带货商品。
        :type need_cps_product: Optional[bool]
        :returns: GetWindowProductResponse 对象，包含 product、cps_products。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetWindowProductResponse]

        https://developers.weixin.qq.com/doc/channels/api/channels/windowproduct/api_getwindowproduct.md
        """
        return self._request(
            "POST",
            "/channels/ec/window/product/get",
            json=GetWindowProductRequest(
                product_id=product_id, appid=appid, need_cps_product=need_cps_product
            ).to_payload(),
            result_processor=account_response_parser(GetWindowProductResponse),
        )

    @validate_request
    def getwindowproductlist(
        self,
        *,
        page_size: int,
        appid: Optional[str] = None,
        branch_id: Optional[int] = None,
        page_index: Optional[int] = 1,
        last_buffer: Optional[str] = None,
        need_total_num: Optional[bool] = None,
        query_cps_product: Optional[bool] = None,
    ) -> AccountResponse[GetWindowProductListResponse]:
        """接口英文名：getwindowproductlist

        该接口用于获取已添加到橱窗的商品列表。

        :param page_size: 单页商品数（不超过200）。
        :type page_size: int
        :param appid: 用于指定查询某个店铺来源的商品。
        :type appid: Optional[str]
        :param branch_id: 用于指定查询属于某个分店ID下的商品。
        :type branch_id: Optional[int]
        :param page_index: 页面下标，下标从1开始，默认为1。
        :type page_index: Optional[int]
        :param last_buffer: 由上次请求返回，顺序翻页时需要传入, 会从上次返回的结果往后翻一页（填了该值后page_index不生效）。
        :type last_buffer: Optional[str]
        :param need_total_num: 是否需要返回满足筛选条件的商品总数。
        :type need_total_num: Optional[bool]
        :param query_cps_product: 是否仅查询橱窗中的带货商品。
        :type query_cps_product: Optional[bool]
        :returns: GetWindowProductListResponse 对象，包含 products、last_buffer、total_num。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetWindowProductListResponse]

        https://developers.weixin.qq.com/doc/channels/api/channels/windowproduct/api_getwindowproductlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/window/product/list/get",
            json=GetWindowProductListRequest(
                appid=appid,
                branch_id=branch_id,
                page_size=page_size,
                page_index=page_index,
                last_buffer=last_buffer,
                need_total_num=need_total_num,
                query_cps_product=query_cps_product,
            ).to_payload(),
            result_processor=account_response_parser(GetWindowProductListResponse),
        )

    @validate_request
    def offwindowproduct(self, *, product_id: str, appid: str) -> StatusResponse:
        """接口英文名：offwindowproduct

        该接口用于下架橱窗商品。

        :param product_id: 橱窗商品ID。
        :type product_id: str
        :param appid: 商品来源店铺的appid。
        :type appid: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/channels/api/channels/windowproduct/api_offwindowproduct.md
        """
        return self._request(
            "POST",
            "/channels/ec/window/product/off",
            json=OffwindowproductRequest(
                product_id=product_id, appid=appid
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
