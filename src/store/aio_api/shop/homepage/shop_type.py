# Generated from src/store/api/shop/homepage/shop_type.py by tools/generate_aio_api.py.
"""微信小店首页店铺类型接口."""

from .....core.request import JSON, validate_request
from .....core.responses import response_parser
from ....models.shop.homepage.shop_type import (
    GetClassificationProductListRequest,
    GetClassificationProductListResponse,
    GetClassificationTreeResponse,
)
from ..._api import StoreAPI


class ShopTypeAPI(StoreAPI):
    """微信小店首页店铺类型接口."""

    @validate_request
    async def get_classification_tree(self) -> GetClassificationTreeResponse:
        """接口英文名：getclassificationtree.

        该接口用于获取在店铺主页展示的商品分类。

        Returns:
            GetClassificationTreeResponse: 包含 tree、version。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/homepage/shoptype/api_getclassificationtree.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/store/classification/tree/get",
            result_processor=response_parser(GetClassificationTreeResponse),
        )

    @validate_request
    async def get_classification_product_list(
        self, *, req: JSON
    ) -> GetClassificationProductListResponse:
        """接口英文名：GetClassificationProductList.

        该接口用于获取分类关联的商品ID列表。

        Args:
            req (JSON): 商品分类查询条件。

                - level_1_id（数值）
                - level_2_id（数值）
                - page_context（str，翻页上下文，由上次请求返回）
                - page_size（数值，每页数量）

        Returns:
            GetClassificationProductListResponse: 包含 product_ids、page_context。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/homepage/shoptype/api_getclassificationproductlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/store/classification/tree/product/get",
            json=GetClassificationProductListRequest(req=req).to_payload(),
            result_processor=response_parser(GetClassificationProductListResponse),
        )
