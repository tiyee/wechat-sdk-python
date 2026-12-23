# Generated from src/store/api/supplier/dropship/dropship_order.py by tools/generate_aio_api.py.
"""微信小店一件代发订单接口."""

from typing import Optional

from .....core.request import JSON, renamed_keywords, validate_request
from .....core.responses import response_parser
from ....models.supplier.dropship.dropship_order import (
    DropShipGetRequest,
    DropShipGetResponse,
    DropShipListRequest,
    DropShipListResponse,
    DropShipSearchRequest,
    DropShipSearchResponse,
)
from ..._api import StoreAPI


class DropshipOrderAPI(StoreAPI):
    """微信小店一件代发订单接口."""

    @renamed_keywords(shop_appid="shop_app_id")
    @validate_request
    async def dropship_list(
        self,
        *,
        create_time_range: Optional[JSON] = None,
        status: Optional[int] = None,
        shop_app_id: Optional[str] = None,
        page_info: Optional[JSON] = None,
        order_id: Optional[str] = None,
        update_time_range: Optional[JSON] = None,
    ) -> DropShipListResponse:
        """接口英文名：dropship_list.

        该接口用于获取代发单列表。

        Args:
            create_time_range (Optional[JSON]): 代发单创建时间范围。

                - start_time（数值，秒级时间戳（距离end_time不可超过7天））
                - end_time（数值，秒级时间戳（距离start_time不可超过7天））
            status (Optional[int]): 代发单状态，100 待发货、199 部分发货、200 已发货、300 已取消。
            shop_app_id (Optional[str]): 商家appid。
            page_info (Optional[JSON]): 分页参数，上一页请求返回。

                - offset（数值，游标，从0开始）
                - limit（数值）
                - next_key（str）
            order_id (Optional[str]): 订单号，非必填，可通过订单号反查代发单。
            update_time_range (Optional[JSON]): 代发单更新时间范围。

                - start_time（数值，秒级时间戳（距离end_time不可超过7天））
                - end_time（数值，秒级时间戳（距离start_time不可超过7天））

        Returns:
            DropShipListResponse: 包含 ds_order_id_list、next_page、total、has_more。

        Notes:
            https://developers.weixin.qq.com/doc/store/supplier/api/dropship/dropship-order/api_dropship_list.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/order/dropship/supplier/list",
            json=DropShipListRequest(
                create_time_range=create_time_range,
                status=status,
                shop_appid=shop_app_id,
                page_info=page_info,
                order_id=order_id,
                update_time_range=update_time_range,
            ).to_payload(),
            result_processor=response_parser(DropShipListResponse),
        )

    @validate_request
    async def dropship_get(self, *, ds_order_id: str) -> DropShipGetResponse:
        """接口英文名：dropship_get.

        该接口用于查询代发单详情。

        Args:
            ds_order_id (str): 代发单号。

        Returns:
            DropShipGetResponse: dropship_order 表示代发单结构。

        Notes:
            https://developers.weixin.qq.com/doc/store/supplier/api/dropship/dropship-order/api_dropship_get.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/order/dropship/supplier/get",
            json=DropShipGetRequest(ds_order_id=ds_order_id).to_payload(),
            result_processor=response_parser(DropShipGetResponse),
        )

    @validate_request
    async def dropship_search(
        self, *, search_condition: JSON, page_info: Optional[JSON] = None
    ) -> DropShipSearchResponse:
        """接口英文名：dropship_search.

        该接口用于搜索代发单。

        Args:
            search_condition (JSON): 搜索条件。

                - order_id（数值，订单号，非必填，可根据订单号反查代发单）
                - shop_appid（str，商家appid）
                - status（数值，代发单状态，100 待发货、199 部分发货、200 已发货、300 已取消）
                - create_time_range（对象，代发单创建时间范围）
                - waybill_id（str，运单号，只可独立查询）
                - order_create_time_range（对象，订单下单时间范围）
                - product_code（str，商品编码）
                - spu_name（str，商品名称）
                - shop_appname（str，商家名称）
                - merchant_notes（str，商家备注）
                - update_time_range（对象，代发单更新时间范围）
            page_info (Optional[JSON]): 分页参数，上一页请求返回。

                - offset（数值，游标，从0开始）
                - limit（数值）
                - next_key（str，分页标识，代替offset，分页性能更优）

        Returns:
            DropShipSearchResponse: 包含 ds_order_id_list、next_page、total、has_more。

        Notes:
            https://developers.weixin.qq.com/doc/store/supplier/api/dropship/dropship-order/api_dropship_search.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/order/dropship/supplier/search",
            json=DropShipSearchRequest(
                search_condition=search_condition, page_info=page_info
            ).to_payload(),
            result_processor=response_parser(DropShipSearchResponse),
        )
