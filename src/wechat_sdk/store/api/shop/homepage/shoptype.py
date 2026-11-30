from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.homepage.shoptype import (
    GetClassificationProductListRequest,
    GetClassificationProductListResponse,
    GetClassificationTreeResponse,
)


class ShoptypeAPI(StoreAPI):
    @validate_request
    def getclassificationtree(self) -> AccountResponse[GetClassificationTreeResponse]:
        """接口英文名：getclassificationtree

        该接口用于获取在店铺主页展示的商品分类。

        :returns: GetClassificationTreeResponse 对象，包含 tree、version。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetClassificationTreeResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/homepage/shoptype/api_getclassificationtree.md
        """
        return self._request(
            "POST",
            "/channels/ec/store/classification/tree/get",
            result_processor=account_response_parser(GetClassificationTreeResponse),
        )

    @validate_request
    def getclassificationproductlist(
        self, *, req: JSON
    ) -> AccountResponse[GetClassificationProductListResponse]:
        """接口英文名：GetClassificationProductList

        该接口用于获取分类关联的商品ID列表。

        :param req: 商品分类查询条件。

            - level_1_id（数值）
            - level_2_id（数值）
            - page_context（str，翻页上下文，由上次请求返回）
            - page_size（数值，每页数量）

        :type req: JSON
        :returns: GetClassificationProductListResponse 对象，包含 product_ids、page_context。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetClassificationProductListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/homepage/shoptype/api_getclassificationproductlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/store/classification/tree/product/get",
            json=GetClassificationProductListRequest(req=req).to_payload(),
            result_processor=account_response_parser(
                GetClassificationProductListResponse
            ),
        )
