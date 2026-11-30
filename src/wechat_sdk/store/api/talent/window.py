from typing import Optional, Union

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.talent.window import (
    GetProductDetailRequest,
    GetProductDetailResponse,
    GetProductListRequest,
    GetProductListResponse,
)


class WindowAPI(StoreAPI):
    @validate_request
    def get_product_list(
        self,
        *,
        page_size: int,
        page_index: Optional[int] = None,
        last_buffer: Optional[str] = None,
    ) -> AccountResponse[GetProductListResponse]:
        """接口英文名：get_product_list

        该接口用于获取达人橱窗商品列表。

        :param page_size: 单页商品数（不超过500）。
        :type page_size: int
        :param page_index: 页面下标，下标从1开始 (不可以与last_buffer一起填写)。
        :type page_index: Optional[int]
        :param last_buffer: 由上次请求返回，顺序翻页时需要传入, 会从上次返回的结果往后翻一页（不可以与page_index一起填写）。
        :type last_buffer: Optional[str]
        :returns: GetProductListResponse 对象，包含 products、last_buffer。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetProductListResponse]

        https://developers.weixin.qq.com/doc/store/talent/openapi/window/api_get_product_list.md
        """
        return self._request(
            "POST",
            "/channels/ec/talent/window/product/list/get",
            json=GetProductListRequest(
                page_size=page_size, page_index=page_index, last_buffer=last_buffer
            ).to_payload(),
            result_processor=account_response_parser(GetProductListResponse),
        )

    @validate_request
    def get_product_detail(
        self, *, product_id: Union[str, int]
    ) -> AccountResponse[GetProductDetailResponse]:
        """接口英文名：get_product_detail

        该接口用于获取达人橱窗商品详情。

        :param product_id: 橱窗商品ID(可以从"获取达人橱窗商品列表"接口获取)。
        :type product_id: Union[str, int]
        :returns: GetProductDetailResponse 对象中的 product 表示橱窗商品详情。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetProductDetailResponse]

        https://developers.weixin.qq.com/doc/store/talent/openapi/window/api_get_product_detail.md
        """
        return self._request(
            "POST",
            "/channels/ec/talent/window/product/get",
            json=GetProductDetailRequest(product_id=str(product_id)).to_payload(),
            result_processor=account_response_parser(GetProductDetailResponse),
        )
