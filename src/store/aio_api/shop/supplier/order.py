# Generated from src/store/api/shop/supplier/order.py by tools/generate_aio_api.py.
from typing import List, Optional

from wechat_sdk.core.request import JSON, renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.store.aio_api._api import StoreAPI
from wechat_sdk.store.models.shop.supplier.order import (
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


class OrderAPI(StoreAPI):
    @renamed_keywords(supplier_appid="supplier_app_id")
    @validate_request
    async def dropship_assign(
        self, *, order_id: str, supplier_app_id: str, dropship_product_list: List[JSON]
    ) -> StatusResponse:
        """接口英文名：dropship_assign

        该接口用于分配订单代发。

        :param order_id: 订单号。
        :type order_id: str
        :param supplier_app_id: 供货商appid。
        :type supplier_app_id: str
        :param dropship_product_list: 代发商品信息。
            每个元素使用以下字段。

            - spu_id（str，商品spuid）
            - sku_id（str，商品skuid）
            - product_cnt（数值，数量）

        :type dropship_product_list: List[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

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
        """接口英文名：dropship_cancel

        该接口用于取消分配代发单。

        :param order_id: 订单号。
        :type order_id: str
        :param ds_order_id: 代发单号。
        :type ds_order_id: str
        :param dropship_product_list: 代发商品信息。
            每个元素使用以下字段。

            - spu_id（str，商品spuid）
            - sku_id（str，商品skuid）
            - product_cnt（数值，数量）

        :type dropship_product_list: List[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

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
        """接口英文名：dropship_get

        该接口用于查询代发单详情。

        :param ds_order_id: 代发单号。
        :type ds_order_id: str
        :returns: DropShipGetResponse 对象中的 dropship_order 表示代发单结构。
        :rtype: DropShipGetResponse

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
        """接口英文名：dropship_list

        该接口用于拉取代发单列表。

        :param order_id: 订单号，非必填，可根据订单号反查代发单。
        :type order_id: Optional[int]
        :param supplier_app_id: 供货商appid。
        :type supplier_app_id: Optional[str]
        :param status: 代发单状态。
        :type status: Optional[int]
        :param create_time_range: 代发单创建时间范围。

            - start_time（数值，秒级时间戳（距离end_time不可超过7天））
            - end_time（数值，秒级时间戳（距离start_time不可超过7天））

        :type create_time_range: Optional[JSON]
        :param page_info: 分页参数，上一页请求返回。

            - offset（数值，游标，从0开始）
            - limit（数值）
            - next_key（str）

        :type page_info: Optional[JSON]
        :param update_time_range: 代发单更新时间范围。

            - start_time（数值，秒级时间戳（距离end_time不可超过7天））
            - end_time（数值，秒级时间戳（距离start_time不可超过7天））

        :type update_time_range: Optional[JSON]
        :returns: DropShipListResponse 对象，包含 ds_order_id_list、next_page、total、has_more。
        :rtype: DropShipListResponse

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
        """接口英文名：dropship_search

        该接口用于搜索代发单。

        :param search_condition: 搜索条件。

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

        :type search_condition: JSON
        :param page_info: 分页参数，上一页请求返回。

            - offset（数值，游标，从0开始）
            - limit（数值）
            - next_key（str，分页标识，代替offset，分页性能更优）

        :type page_info: Optional[JSON]
        :returns: DropShipSearchResponse 对象，包含 ds_order_id_list、next_page、total、has_more。
        :rtype: DropShipSearchResponse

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
