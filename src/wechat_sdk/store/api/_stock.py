from typing import Any, List, Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models._stock import (
    BatchGetStockRequest,
    BatchGetStockResponse,
    GetStockFlowRequest,
    GetStockFlowResponse,
    GetStockRequest,
    GetStockResponse,
    StatusResponse,
    UpdatestockRequest,
)


class ProductStockAPI(StoreAPI):
    @validate_request
    def getstock(
        self, *, product_id: str, sku_id: str
    ) -> AccountResponse[GetStockResponse]:
        """接口英文名：getstock

        该接口用于按商品 ID 和 SKU ID 查询该规格的库存。

        :param product_id: 内部商品 ID。
        :type product_id: str
        :param sku_id: 内部 sku_id。
        :type sku_id: str
        :returns: GetStockResponse 对象。data.normal_stock_num 为通用库存数量，data.total_stock_num 为总库存数量，分仓库存见 data.warehouse_stocks。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetStockResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/stock/api_getstock.md
        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product-stock/api_getstock.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/stock/get",
            json=GetStockRequest(product_id=product_id, sku_id=sku_id).to_payload(),
            result_processor=account_response_parser(GetStockResponse),
        )

    @validate_request
    def batchgetstock(
        self,
        *,
        product_id: List[Any],
        stock_type: Optional[int] = 0,
        finder_id: Optional[str] = None,
        stock_type_id: Optional[str] = None,
    ) -> AccountResponse[BatchGetStockResponse]:
        """接口英文名：batchgetstock

        该接口用于批量获取库存信息。

        :param product_id: 商品 ID 列表，上限为 50。
        :type product_id: List[Any]
        :param stock_type: 不填默认为 0。
        :type stock_type: Optional[int]
        :param finder_id: 达人的视频号 finder_id ，若 StockType 为 1 则必填。
        :type finder_id: Optional[str]
        :param stock_type_id: 库存类型 id ，若 StockType 不为 0 且不为 1 则必填。
        :type stock_type_id: Optional[str]
        :returns: BatchGetStockResponse 对象，业务结果位于 data，其中的字段有 spu_stock_list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[BatchGetStockResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/stock/api_batchgetstock.md
        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product-stock/api_batchgetstock.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/stock/batchget",
            json=BatchGetStockRequest(
                product_id=product_id,
                stock_type=stock_type,
                finder_id=finder_id,
                stock_type_id=stock_type_id,
            ).to_payload(),
            result_processor=account_response_parser(BatchGetStockResponse),
        )

    @validate_request
    def getstockflow(
        self,
        *,
        product_id: int,
        sku_id: int,
        stock_type: int,
        begin_time: int,
        end_time: int,
        page_size: int,
        finder_id: Optional[str] = None,
        op_type_list: Optional[List[int]] = None,
        next_key: Optional[str] = None,
        stock_type_id: Optional[str] = None,
    ) -> AccountResponse[GetStockFlowResponse]:
        """接口英文名：getstockflow

        该接口用于获取库存流水。

        :param product_id: 内部商品 ID。
        :type product_id: int
        :param sku_id: 内部 sku_id。
        :type sku_id: int
        :param stock_type: 库存类型。
        :type stock_type: int
        :param begin_time: 时间范围开始时间戳，秒级。
        :type begin_time: int
        :param end_time: 时间范围结束时间戳，秒级。
        :type end_time: int
        :param page_size: 每页数量。
        :type page_size: int
        :param finder_id: 达人的视频号 finder_id ，若 StockType 为 1 则必填。
        :type finder_id: Optional[str]
        :param op_type_list: 库存事件类型。
        :type op_type_list: Optional[List[int]]
        :param next_key: 由上次请求返回，记录翻页的上下文。
        :type next_key: Optional[str]
        :param stock_type_id: 库存类型 id ，若 StockType 不为 0 且不为 1 则必填。
        :type stock_type_id: Optional[str]
        :returns: GetStockFlowResponse 对象，业务结果位于 data，其中的字段有 next_key、stock_flow_info_list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetStockFlowResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/stock/api_getstockflow.md
        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product-stock/api_getstockflow.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/stock/getflow",
            json=GetStockFlowRequest(
                product_id=product_id,
                sku_id=sku_id,
                stock_type=stock_type,
                finder_id=finder_id,
                begin_time=begin_time,
                end_time=end_time,
                op_type_list=op_type_list,
                page_size=page_size,
                next_key=next_key,
                stock_type_id=stock_type_id,
            ).to_payload(),
            result_processor=account_response_parser(GetStockFlowResponse),
        )

    @validate_request
    def updatestock(
        self, *, product_id: str, sku_id: str, diff_type: int, num: int
    ) -> StatusResponse:
        """接口英文名：updatestock

        该接口用于快速更新库存。

        :param product_id: 内部商品 ID。
        :type product_id: str
        :param sku_id: 内部 sku_id。
        :type sku_id: str
        :param diff_type: 修改类型。 1=增加，2=减少，3=设置。 建议使用 1 或 2 ，不建议使用 3 ，因为使用 3 在高并发场景可能会出现预期外表现。
        :type diff_type: int
        :param num: 增加、减少或者设置的库存值。
        :type num: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/stock/api_updatestock.md
        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product-stock/api_updatestock.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/stock/update",
            json=UpdatestockRequest(
                product_id=product_id, sku_id=sku_id, diff_type=diff_type, num=num
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
