# Generated from src/store/api/shop/homepage/shop_type.py by tools/generate_aio_api.py.
from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.store.aio_api._api import StoreAPI
from wechat_sdk.store.models.shop.homepage.shop_type import (
    GetClassificationProductListRequest,
    GetClassificationProductListResponse,
    GetClassificationTreeResponse,
)


class ShopTypeAPI(StoreAPI):
    @validate_request
    async def get_classification_tree(self) -> GetClassificationTreeResponse:
        """接口英文名：getclassificationtree

        该接口用于获取在店铺主页展示的商品分类。

        :returns: GetClassificationTreeResponse 对象，包含 tree、version。
        :rtype: GetClassificationTreeResponse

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
        """接口英文名：GetClassificationProductList

        该接口用于获取分类关联的商品ID列表。

        :param req: 商品分类查询条件。

            - level_1_id（数值）
            - level_2_id（数值）
            - page_context（str，翻页上下文，由上次请求返回）
            - page_size（数值，每页数量）

        :type req: JSON
        :returns: GetClassificationProductListResponse 对象，包含 product_ids、page_context。
        :rtype: GetClassificationProductListResponse

        https://developers.weixin.qq.com/doc/store/shop/API/homepage/shoptype/api_getclassificationproductlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/store/classification/tree/product/get",
            json=GetClassificationProductListRequest(req=req).to_payload(),
            result_processor=response_parser(GetClassificationProductListResponse),
        )
