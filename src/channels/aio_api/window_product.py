# Generated from src/channels/api/window_product.py by tools/generate_aio_api.py.
from typing import Optional, Union

from wechat_sdk.channels.aio_api._api import ChannelsAPI
from wechat_sdk.channels.models.window_product import (
    AddWindowProductRequest,
    GetWindowProductListRequest,
    GetWindowProductListResponse,
    GetWindowProductRequest,
    GetWindowProductResponse,
    OffWindowProductRequest,
    StatusResponse,
)
from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser


class WindowProductAPI(ChannelsAPI):
    @renamed_keywords(appid="app_id")
    @validate_request
    async def add_window_product(
        self,
        *,
        product_id: Union[int, str],
        app_id: str,
        is_hide_for_window: Optional[bool] = False,
    ) -> StatusResponse:
        """接口英文名：addwindowproduct

        该接口用于上架商品到橱窗。

        :param product_id: 橱窗商品ID。
        :type product_id: Union[int, str]
        :param app_id: 商品来源店铺的appid。
        :type app_id: str
        :param is_hide_for_window: 是否需要在个人橱窗页隐藏 (默认为false)。
        :type is_hide_for_window: Optional[bool]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/channels/api/channels/windowproduct/api_addwindowproduct.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/window/product/add",
            json=AddWindowProductRequest(
                product_id=product_id,
                appid=app_id,
                is_hide_for_window=is_hide_for_window,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(appid="app_id")
    @validate_request
    async def get_window_product(
        self, *, product_id: str, app_id: str, need_cps_product: Optional[bool] = None
    ) -> GetWindowProductResponse:
        """接口英文名：getwindowproduct

        该接口用于获取橱窗商品详情。

        :param product_id: 橱窗商品ID。
        :type product_id: str
        :param app_id: 商品来源店铺的appid，need_cps_product为true时可留空, 否则必填。
        :type app_id: str
        :param need_cps_product: 是否查询带货商品。
        :type need_cps_product: Optional[bool]
        :returns: GetWindowProductResponse 对象，包含 product、cps_products。
        :rtype: GetWindowProductResponse

        https://developers.weixin.qq.com/doc/channels/api/channels/windowproduct/api_getwindowproduct.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/window/product/get",
            json=GetWindowProductRequest(
                product_id=product_id, appid=app_id, need_cps_product=need_cps_product
            ).to_payload(),
            result_processor=response_parser(GetWindowProductResponse),
        )

    @renamed_keywords(appid="app_id")
    @validate_request
    async def get_window_product_list(
        self,
        *,
        page_size: int,
        app_id: Optional[str] = None,
        branch_id: Optional[int] = None,
        page_index: Optional[int] = 1,
        last_buffer: Optional[str] = None,
        need_total_num: Optional[bool] = None,
        query_cps_product: Optional[bool] = None,
    ) -> GetWindowProductListResponse:
        """接口英文名：getwindowproductlist

        该接口用于获取已添加到橱窗的商品列表。

        :param page_size: 单页商品数（不超过200）。
        :type page_size: int
        :param app_id: 用于指定查询某个店铺来源的商品。
        :type app_id: Optional[str]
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
        :returns: GetWindowProductListResponse 对象，包含 products、last_buffer、total_num。
        :rtype: GetWindowProductListResponse

        https://developers.weixin.qq.com/doc/channels/api/channels/windowproduct/api_getwindowproductlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/window/product/list/get",
            json=GetWindowProductListRequest(
                appid=app_id,
                branch_id=branch_id,
                page_size=page_size,
                page_index=page_index,
                last_buffer=last_buffer,
                need_total_num=need_total_num,
                query_cps_product=query_cps_product,
            ).to_payload(),
            result_processor=response_parser(GetWindowProductListResponse),
        )

    @renamed_keywords(appid="app_id")
    @validate_request
    async def off_window_product(
        self, *, product_id: str, app_id: str
    ) -> StatusResponse:
        """接口英文名：offwindowproduct

        该接口用于下架橱窗商品。

        :param product_id: 橱窗商品ID。
        :type product_id: str
        :param app_id: 商品来源店铺的appid。
        :type app_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/channels/api/channels/windowproduct/api_offwindowproduct.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/window/product/off",
            json=OffWindowProductRequest(
                product_id=product_id, appid=app_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
