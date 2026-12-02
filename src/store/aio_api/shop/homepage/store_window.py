# Generated from src/store/api/shop/homepage/store_window.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.store.aio_api._api import StoreAPI
from wechat_sdk.store.models.shop.homepage.store_window import (
    GetStoreWindowProductListRequest,
    GetStoreWindowProductListResponse,
    HideStoreWindowProductRequest,
    ReorderStoreWindowProductRequest,
    SetTopStoreWindowProductRequest,
    StatusResponse,
)


class StoreWindowAPI(StoreAPI):
    @validate_request
    async def get_store_window_product_list(
        self, *, page_size: int = 10, next_key: Optional[str] = None
    ) -> GetStoreWindowProductListResponse:
        """接口英文名：getstorewindowproductlist

        该接口用于获取主页展示商品列表。

        :param page_size: 每页数量（默认 10，不超过 30）。
        :type page_size: int
        :param next_key: 翻页上下文，由上次请求返回。
        :type next_key: Optional[str]
        :returns: GetStoreWindowProductListResponse 对象，包含 products、next_key、total_num。
        :rtype: GetStoreWindowProductListResponse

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
        """接口英文名：reorderstorewindowproduct

        该接口用于重新排序主页展示商品。

        :param product_id: 商品 ID。
        :type product_id: str
        :param index_num: 商品重新排序后的新序号，最大移动步长为 500。
        :type index_num: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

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
        """接口英文名：hidestorewindowproduct

        该接口用于隐藏小店主页商品。

        :param product_id: 商品 ID。
        :type product_id: str
        :param is_set_hide: 是否隐藏。1=隐藏，0=取消隐藏。
        :type is_set_hide: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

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
        """接口英文名：settopstorewindowproduct

        该接口用于置顶小店主页商品。

        :param product_id: 商品 ID。
        :type product_id: str
        :param is_set_top: 是否置顶。1=置顶，0=取消置顶。
        :type is_set_top: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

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
