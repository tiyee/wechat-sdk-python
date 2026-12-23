# Generated from src/store/api/shop/supplier/order.py by tools/generate_aio_api.py.
"""微信小店供货商订单接口."""

from typing import List, Optional

from .....core.request import JSON, renamed_keywords, validate_request
from .....core.responses import response_parser
from ....models.shop.supplier.order import (
    DropshipAssignRequest,
    DropshipCancelRequest,
    DropShipGetRequest,
    DropShipGetResponse,
    DropShipListRequest,
    DropShipListResponse,
    DropShipSearchRequest,
    DropShipSearchResponse,
    StatusResponse,
)
from ..._api import StoreAPI


class OrderAPI(StoreAPI):
    """微信小店供货商订单接口."""

    @renamed_keywords(supplier_appid="supplier_app_id")
    @validate_request
    async def dropship_assign(
        self, *, order_id: str, supplier_app_id: str, dropship_product_list: List[JSON]
    ) -> StatusResponse:
        """接口英文名：dropship_assign.

        该接口用于分配订单代发。

        Args:
            order_id (str): 订单号。
            supplier_app_id (str): 供货商appid。
            dropship_product_list (List[JSON]): 代发商品信息。
                每个元素使用以下字段。

                - spu_id（str，商品spuid）
                - sku_id（str，商品skuid）
                - product_cnt（数值，数量）

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/supplier/order/api_dropship_assign.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/order/dropship/assign",
            json=DropshipAssignRequest(
                order_id=order_id,
                supplier_appid=supplier_app_id,
                dropship_product_list=dropship_product_list,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def dropship_cancel(
        self, *, order_id: str, ds_order_id: str, dropship_product_list: List[JSON]
    ) -> StatusResponse:
        """接口英文名：dropship_cancel.

        该接口用于取消分配代发单。

        Args:
            order_id (str): 订单号。
            ds_order_id (str): 代发单号。
            dropship_product_list (List[JSON]): 代发商品信息。
                每个元素使用以下字段。

                - spu_id（str，商品spuid）
                - sku_id（str，商品skuid）
                - product_cnt（数值，数量）

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/supplier/order/api_dropship_cancel.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/order/dropship/cancel",
            json=DropshipCancelRequest(
                order_id=order_id,
                ds_order_id=ds_order_id,
                dropship_product_list=dropship_product_list,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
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
            https://developers.weixin.qq.com/doc/store/shop/API/supplier/order/api_dropship_get.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/order/dropship/get",
            json=DropShipGetRequest(ds_order_id=ds_order_id).to_payload(),
            result_processor=response_parser(DropShipGetResponse),
        )

    @renamed_keywords(supplier_appid="supplier_app_id")
    @validate_request
    async def dropship_list(
        self,
        *,
        order_id: Optional[int] = None,
        supplier_app_id: Optional[str] = None,
        status: Optional[int] = None,
        create_time_range: Optional[JSON] = None,
        page_info: Optional[JSON] = None,
        update_time_range: Optional[JSON] = None,
    ) -> DropShipListResponse:
        """接口英文名：dropship_list.

        该接口用于拉取代发单列表。

        Args:
            order_id (Optional[int]): 订单号，非必填，可根据订单号反查代发单。
            supplier_app_id (Optional[str]): 供货商appid。
            status (Optional[int]): 代发单状态。
            create_time_range (Optional[JSON]): 代发单创建时间范围。

                - start_time（数值，秒级时间戳（距离end_time不可超过7天））
                - end_time（数值，秒级时间戳（距离start_time不可超过7天））
            page_info (Optional[JSON]): 分页参数，上一页请求返回。

                - offset（数值，游标，从0开始）
                - limit（数值）
                - next_key（str）
            update_time_range (Optional[JSON]): 代发单更新时间范围。

                - start_time（数值，秒级时间戳（距离end_time不可超过7天））
                - end_time（数值，秒级时间戳（距离start_time不可超过7天））

        Returns:
            DropShipListResponse: 包含 ds_order_id_list、next_page、total、has_more。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/supplier/order/api_dropship_list.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/order/dropship/list",
            json=DropShipListRequest(
                order_id=order_id,
                supplier_appid=supplier_app_id,
                status=status,
                create_time_range=create_time_range,
                page_info=page_info,
                update_time_range=update_time_range,
            ).to_payload(),
            result_processor=response_parser(DropShipListResponse),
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
                - supplier_appid（str，供货商appid）
                - status（数值，代发单状态）
                - create_time_range（对象，代发单创建时间范围）
                - waybill_id（str，运单号，只可独立查询）
                - order_create_time_range（对象，订单下单时间范围）
                - product_code（str，商品编码）
                - spu_name（str，商品名称）
                - supplier_appname（str，供货商名称）
                - merchant_notes（str，商家备注）
                - update_time_range（对象，代发单更新时间范围）
            page_info (Optional[JSON]): 分页参数，上一页请求返回。

                - offset（数值，游标，从0开始）
                - limit（数值）
                - next_key（str，分页标识，代替offset，分页性能更优）

        Returns:
            DropShipSearchResponse: 包含 ds_order_id_list、next_page、total、has_more。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/supplier/order/api_dropship_search.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/order/dropship/search",
            json=DropShipSearchRequest(
                search_condition=search_condition, page_info=page_info
            ).to_payload(),
            result_processor=response_parser(DropShipSearchResponse),
        )
