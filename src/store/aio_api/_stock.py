# Generated from src/store/api/_stock.py by tools/generate_aio_api.py.
"""微信小店库存接口."""

from typing import Any, List, Optional

from ...core.request import validate_request
from ...core.responses import response_parser
from ..models._stock import (
    BatchGetStockRequest,
    BatchGetStockResponse,
    GetStockFlowRequest,
    GetStockFlowResponse,
    GetStockRequest,
    GetStockResponse,
    StatusResponse,
    UpdateStockRequest,
)
from ._api import StoreAPI


class ProductStockAPI(StoreAPI):
    """微信小店库存接口."""

    @validate_request
    async def get_stock(self, *, product_id: str, sku_id: str) -> GetStockResponse:
        """接口英文名：getstock.

        该接口用于按商品 ID 和 SKU ID 查询该规格的库存。

        Args:
            product_id (str): 内部商品 ID。
            sku_id (str): 内部 sku_id。

        Returns:
            GetStockResponse: data.normal_stock_num 为通用库存数量，data.total_stock_num 为总库存数量，分仓库存见 data.warehouse_stocks。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/stock/api_getstock.md
            https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product-stock/api_getstock.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/product/stock/get",
            json=GetStockRequest(product_id=product_id, sku_id=sku_id).to_payload(),
            result_processor=response_parser(GetStockResponse),
        )

    @validate_request
    async def batch_get_stock(
        self,
        *,
        product_id: List[Any],
        stock_type: Optional[int] = 0,
        finder_id: Optional[str] = None,
        stock_type_id: Optional[str] = None,
    ) -> BatchGetStockResponse:
        """接口英文名：batchgetstock.

        该接口用于批量获取库存信息。

        Args:
            product_id (List[Any]): 商品 ID 列表，上限为 50。
            stock_type (Optional[int]): 不填默认为 0。
            finder_id (Optional[str]): 达人的视频号 finder_id ，若 StockType 为 1 则必填。
            stock_type_id (Optional[str]): 库存类型 id ，若 StockType 不为 0 且不为 1 则必填。

        Returns:
            BatchGetStockResponse: 业务结果位于 data，其中的字段有 spu_stock_list。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/stock/api_batchgetstock.md
            https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product-stock/api_batchgetstock.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/product/stock/batchget",
            json=BatchGetStockRequest(
                product_id=product_id,
                stock_type=stock_type,
                finder_id=finder_id,
                stock_type_id=stock_type_id,
            ).to_payload(),
            result_processor=response_parser(BatchGetStockResponse),
        )

    @validate_request
    async def get_stock_flow(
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
    ) -> GetStockFlowResponse:
        """接口英文名：getstockflow.

        该接口用于获取库存流水。

        Args:
            product_id (int): 内部商品 ID。
            sku_id (int): 内部 sku_id。
            stock_type (int): 库存类型。
            begin_time (int): 时间范围开始时间戳，秒级。
            end_time (int): 时间范围结束时间戳，秒级。
            page_size (int): 每页数量。
            finder_id (Optional[str]): 达人的视频号 finder_id ，若 StockType 为 1 则必填。
            op_type_list (Optional[List[int]]): 库存事件类型。
            next_key (Optional[str]): 由上次请求返回，记录翻页的上下文。
            stock_type_id (Optional[str]): 库存类型 id ，若 StockType 不为 0 且不为 1 则必填。

        Returns:
            GetStockFlowResponse: 业务结果位于 data，其中的字段有 next_key、stock_flow_info_list。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/stock/api_getstockflow.md
            https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product-stock/api_getstockflow.md
        """
        return await self._arequest(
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
            result_processor=response_parser(GetStockFlowResponse),
        )

    @validate_request
    async def update_stock(
        self, *, product_id: str, sku_id: str, diff_type: int, num: int
    ) -> StatusResponse:
        """接口英文名：updatestock.

        该接口用于快速更新库存。

        Args:
            product_id (str): 内部商品 ID。
            sku_id (str): 内部 sku_id。
            diff_type (int): 修改类型。 1=增加，2=减少，3=设置。 建议使用 1 或 2 ，不建议使用 3 ，因为使用 3 在高并发场景可能会出现预期外表现。
            num (int): 增加、减少或者设置的库存值。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/stock/api_updatestock.md
            https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product-stock/api_updatestock.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/product/stock/update",
            json=UpdateStockRequest(
                product_id=product_id, sku_id=sku_id, diff_type=diff_type, num=num
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
