# Generated from src/store/api/supplier/supply/supply_order.py by tools/generate_aio_api.py.
"""微信小店供货订单接口."""

from typing import Optional

from .....core.request import JSON, renamed_keywords, validate_request
from .....core.responses import response_parser
from ....models.supplier.supply.supply_order import (
    SupplyOrderGetRequest,
    SupplyOrderGetResponse,
    SupplyOrderListRequest,
    SupplyOrderListResponse,
    SupplyOrderSearchRequest,
    SupplyOrderSearchResponse,
)
from ..._api import StoreAPI


class SupplyOrderAPI(StoreAPI):
    """微信小店供货订单接口."""

    @renamed_keywords(shop_appid="shop_app_id")
    @validate_request
    async def supply_order_list(
        self,
        *,
        create_time_range: Optional[JSON] = None,
        status: Optional[int] = None,
        shop_app_id: Optional[str] = None,
        page_info: Optional[JSON] = None,
        order_id: Optional[str] = None,
        update_time_range: Optional[JSON] = None,
    ) -> SupplyOrderListResponse:
        """接口英文名：supplyorder_list.

        该接口用于获取供货单列表。

        Args:
            create_time_range (Optional[JSON]): 供货单创建时间范围。

                - start_time（数值，秒级时间戳（距离end_time不可超过7天））
                - end_time（数值，秒级时间戳（距离start_time不可超过7天））
            status (Optional[int]): 供货单状态，100 待发货、199 部分发货、200 已发货、300 已取消、400 已完成。
            shop_app_id (Optional[str]): 商家appid。
            page_info (Optional[JSON]): 分页参数，上一页请求返回。

                - offset（数值，游标，从0开始）
                - limit（数值）
                - next_key（str）
            order_id (Optional[str]): 订单号，非必填，可通过订单号反查供货单。
            update_time_range (Optional[JSON]): 供货单更新时间范围。

                - start_time（数值，秒级时间戳（距离end_time不可超过7天））
                - end_time（数值，秒级时间戳（距离start_time不可超过7天））

        Returns:
            SupplyOrderListResponse: 包含 supply_order_id_list、next_page、total、has_more。

        Notes:
            https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-order/api_supplyorder_list.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/order/supplyorder/supplier/list",
            json=SupplyOrderListRequest(
                create_time_range=create_time_range,
                status=status,
                shop_appid=shop_app_id,
                page_info=page_info,
                order_id=order_id,
                update_time_range=update_time_range,
            ).to_payload(),
            result_processor=response_parser(SupplyOrderListResponse),
        )

    @validate_request
    async def supply_order_get(self, *, supply_order_id: str) -> SupplyOrderGetResponse:
        """接口英文名：supplyorder_get.

        该接口用于查询供货单详情。

        Args:
            supply_order_id (str): 供货单号。

        Returns:
            SupplyOrderGetResponse: supply_order 表示供货单结构。

        Notes:
            https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-order/api_supplyorder_get.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/order/supplyorder/supplier/get",
            json=SupplyOrderGetRequest(supply_order_id=supply_order_id).to_payload(),
            result_processor=response_parser(SupplyOrderGetResponse),
        )

    @validate_request
    async def supply_order_search(
        self, *, search_condition: JSON, page_info: Optional[JSON] = None
    ) -> SupplyOrderSearchResponse:
        """接口英文名：supplyorder_search.

        该接口用于搜索供货单。

        Args:
            search_condition (JSON): 搜索条件。

                - order_id（数值，订单号，非必填，可根据订单号反查供货单）
                - shop_appid（str，商家appid）
                - status（数值，供货单状态，100 待发货、199 部分发货、200 已发货、300 已取消、400 已完成）
                - create_time_range（对象，供货单创建时间范围）
                - waybill_id（str，运单号）
                - order_create_time_range（对象，订单下单时间范围）
                - product_code（str，货品编码）
                - spu_name（str，货品名称）
                - shop_appname（str，商家名称）
                - merchant_notes（str，商家备注）
                - update_time_range（对象，供货单更新时间范围）
            page_info (Optional[JSON]): 分页参数，上一页请求返回。

                - offset（数值，游标，从0开始）
                - limit（数值）
                - next_key（str）

        Returns:
            SupplyOrderSearchResponse: 包含 supply_order_id_list、next_page、total、has_more。

        Notes:
            https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-order/api_supplyorder_search.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/order/supplyorder/supplier/search",
            json=SupplyOrderSearchRequest(
                search_condition=search_condition, page_info=page_info
            ).to_payload(),
            result_processor=response_parser(SupplyOrderSearchResponse),
        )
