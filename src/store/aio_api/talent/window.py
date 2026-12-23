# Generated from src/store/api/talent/window.py by tools/generate_aio_api.py.
"""微信小店达人橱窗接口."""

from typing import Optional, Union

from ....core.request import validate_request
from ....core.responses import response_parser
from ...models.talent.window import (
    GetProductDetailRequest,
    GetProductDetailResponse,
    GetProductListRequest,
    GetProductListResponse,
)
from .._api import StoreAPI


class WindowAPI(StoreAPI):
    """微信小店达人橱窗接口."""

    @validate_request
    async def get_product_list(
        self,
        *,
        page_size: int,
        page_index: Optional[int] = None,
        last_buffer: Optional[str] = None,
    ) -> GetProductListResponse:
        """接口英文名：get_product_list.

        该接口用于获取达人橱窗商品列表。

        Args:
            page_size (int): 单页商品数（不超过500）。
            page_index (Optional[int]): 页面下标，下标从1开始 (不可以与last_buffer一起填写)。
            last_buffer (Optional[str]): 由上次请求返回，顺序翻页时需要传入, 会从上次返回的结果往后翻一页（不可以与page_index一起填写）。

        Returns:
            GetProductListResponse: 包含 products、last_buffer。

        Notes:
            https://developers.weixin.qq.com/doc/store/talent/openapi/window/api_get_product_list.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/talent/window/product/list/get",
            json=GetProductListRequest(
                page_size=page_size, page_index=page_index, last_buffer=last_buffer
            ).to_payload(),
            result_processor=response_parser(GetProductListResponse),
        )

    @validate_request
    async def get_product_detail(
        self, *, product_id: Union[str, int]
    ) -> GetProductDetailResponse:
        """接口英文名：get_product_detail.

        该接口用于获取达人橱窗商品详情。

        Args:
            product_id (Union[str, int]): 橱窗商品ID(可以从"获取达人橱窗商品列表"接口获取)。

        Returns:
            GetProductDetailResponse: product 表示橱窗商品详情。

        Notes:
            https://developers.weixin.qq.com/doc/store/talent/openapi/window/api_get_product_detail.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/talent/window/product/get",
            json=GetProductDetailRequest(product_id=str(product_id)).to_payload(),
            result_processor=response_parser(GetProductDetailResponse),
        )
