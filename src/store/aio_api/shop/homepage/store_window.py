# Generated from src/store/api/shop/homepage/store_window.py by tools/generate_aio_api.py.
"""微信小店首页店铺橱窗接口."""

from typing import Optional

from .....core.request import validate_request
from .....core.responses import response_parser
from ....models.shop.homepage.store_window import (
    GetStoreWindowProductListRequest,
    GetStoreWindowProductListResponse,
    HideStoreWindowProductRequest,
    ReorderStoreWindowProductRequest,
    SetTopStoreWindowProductRequest,
    StatusResponse,
)
from ..._api import StoreAPI


class StoreWindowAPI(StoreAPI):
    """微信小店首页店铺橱窗接口."""

    @validate_request
    async def get_store_window_product_list(
        self, *, page_size: int = 10, next_key: Optional[str] = None
    ) -> GetStoreWindowProductListResponse:
        """接口英文名：getstorewindowproductlist.

        该接口用于获取主页展示商品列表。

        Args:
            page_size (int): 每页数量（默认 10，不超过 30）。
            next_key (Optional[str]): 翻页上下文，由上次请求返回。

        Returns:
            GetStoreWindowProductListResponse: 包含 products、next_key、total_num。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/homepage/storewindow/api_getstorewindowproductlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/store/window/product/list/get",
            json=GetStoreWindowProductListRequest(
                page_size=page_size, next_key=next_key
            ).to_payload(),
            result_processor=response_parser(GetStoreWindowProductListResponse),
        )

    @validate_request
    async def reorder_store_window_product(
        self, *, product_id: str, index_num: int
    ) -> StatusResponse:
        """接口英文名：reorderstorewindowproduct.

        该接口用于重新排序主页展示商品。

        Args:
            product_id (str): 商品 ID。
            index_num (int): 商品重新排序后的新序号，最大移动步长为 500。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/homepage/storewindow/api_reorderstorewindowproduct.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/store/window/product/reorder",
            json=ReorderStoreWindowProductRequest(
                product_id=product_id, index_num=index_num
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def hide_store_window_product(
        self, *, product_id: str, is_set_hide: int
    ) -> StatusResponse:
        """接口英文名：hidestorewindowproduct.

        该接口用于隐藏小店主页商品。

        Args:
            product_id (str): 商品 ID。
            is_set_hide (int): 是否隐藏。1=隐藏，0=取消隐藏。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/homepage/storewindow/api_hidestorewindowproduct.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/store/window/product/hide",
            json=HideStoreWindowProductRequest(
                product_id=product_id, is_set_hide=is_set_hide
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def set_top_store_window_product(
        self, *, product_id: str, is_set_top: int
    ) -> StatusResponse:
        """接口英文名：settopstorewindowproduct.

        该接口用于置顶小店主页商品。

        Args:
            product_id (str): 商品 ID。
            is_set_top (int): 是否置顶。1=置顶，0=取消置顶。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/homepage/storewindow/api_settopstorewindowproduct.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/store/window/product/settop",
            json=SetTopStoreWindowProductRequest(
                product_id=product_id, is_set_top=is_set_top
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
