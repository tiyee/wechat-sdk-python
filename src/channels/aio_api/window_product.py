# Generated from src/channels/api/window_product.py by tools/generate_aio_api.py.
"""视频号橱窗商品接口."""

from typing import Optional, Union

from ...core.request import renamed_keywords, validate_request
from ...core.responses import response_parser
from ..models.window_product import (
    AddWindowProductRequest,
    GetWindowProductListRequest,
    GetWindowProductListResponse,
    GetWindowProductRequest,
    GetWindowProductResponse,
    OffWindowProductRequest,
    StatusResponse,
)
from ._api import ChannelsAPI


class WindowProductAPI(ChannelsAPI):
    """视频号橱窗商品接口."""

    @renamed_keywords(appid="app_id")
    @validate_request
    async def add_window_product(
        self,
        *,
        product_id: Union[int, str],
        app_id: str,
        is_hide_for_window: Optional[bool] = False,
    ) -> StatusResponse:
        """接口英文名：addwindowproduct.

        该接口用于上架商品到橱窗。

        Args:
            product_id (Union[int, str]): 橱窗商品ID。
            app_id (str): 商品来源店铺的appid。
            is_hide_for_window (Optional[bool]): 是否需要在个人橱窗页隐藏 (默认为false)。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：getwindowproduct.

        该接口用于获取橱窗商品详情。

        Args:
            product_id (str): 橱窗商品ID。
            app_id (str): 商品来源店铺的appid，调用时须显式传入；need_cps_product 为 True 时可传空字符串。
            need_cps_product (Optional[bool]): 是否查询带货商品。

        Returns:
            GetWindowProductResponse: 包含 product、cps_products。

        Notes:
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
        """接口英文名：getwindowproductlist.

        该接口用于获取已添加到橱窗的商品列表。

        Args:
            page_size (int): 单页商品数（不超过200）。
            app_id (Optional[str]): 用于指定查询某个店铺来源的商品。
            branch_id (Optional[int]): 用于指定查询属于某个分店ID下的商品。
            page_index (Optional[int]): 页面下标，下标从1开始，默认为1。
            last_buffer (Optional[str]): 由上次请求返回，顺序翻页时需要传入, 会从上次返回的结果往后翻一页（填了该值后page_index不生效）。
            need_total_num (Optional[bool]): 是否需要返回满足筛选条件的商品总数。
            query_cps_product (Optional[bool]): 是否仅查询橱窗中的带货商品。

        Returns:
            GetWindowProductListResponse: 包含 products、last_buffer、total_num。

        Notes:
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
        """接口英文名：offwindowproduct.

        该接口用于下架橱窗商品。

        Args:
            product_id (str): 橱窗商品ID。
            app_id (str): 商品来源店铺的appid。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
