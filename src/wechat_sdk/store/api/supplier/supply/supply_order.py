from typing import Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.supplier.supply.supply_order import (
    SupplyOrderGetRequest,
    SupplyOrderGetResponse,
    SupplyOrderListRequest,
    SupplyOrderListResponse,
    SupplyOrderSearchRequest,
    SupplyOrderSearchResponse,
)


class SupplyOrderAPI(StoreAPI):
    @validate_request
    def supplyorder_list(
        self,
        *,
        create_time_range: Optional[JSON] = None,
        status: Optional[int] = None,
        shop_appid: Optional[str] = None,
        page_info: Optional[JSON] = None,
        order_id: Optional[str] = None,
        update_time_range: Optional[JSON] = None,
    ) -> AccountResponse[SupplyOrderListResponse]:
        """接口英文名：supplyorder_list

        该接口用于获取供货单列表。

        :param create_time_range: 供货单创建时间范围。

            - start_time（数值，秒级时间戳（距离end_time不可超过7天））
            - end_time（数值，秒级时间戳（距离start_time不可超过7天））

        :type create_time_range: Optional[JSON]
        :param status: 供货单状态，具体枚举值请参考下文。
        :type status: Optional[int]
        :param shop_appid: 商家appid。
        :type shop_appid: Optional[str]
        :param page_info: 分页参数，上一页请求返回。

            - offset（数值，游标，从0开始）
            - limit（数值）
            - next_key（str）

        :type page_info: Optional[JSON]
        :param order_id: 订单号，非必填，可通过订单号反查供货单。
        :type order_id: Optional[str]
        :param update_time_range: 供货单更新时间范围。

            - start_time（数值，秒级时间戳（距离end_time不可超过7天））
            - end_time（数值，秒级时间戳（距离start_time不可超过7天））

        :type update_time_range: Optional[JSON]
        :returns: SupplyOrderListResponse 对象，包含 supply_order_id_list、next_page、total、has_more。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[SupplyOrderListResponse]

        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-order/api_supplyorder_list.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/supplyorder/supplier/list",
            json=SupplyOrderListRequest(
                create_time_range=create_time_range,
                status=status,
                shop_appid=shop_appid,
                page_info=page_info,
                order_id=order_id,
                update_time_range=update_time_range,
            ).to_payload(),
            result_processor=account_response_parser(SupplyOrderListResponse),
        )

    @validate_request
    def supplyorder_get(
        self, *, supply_order_id: str
    ) -> AccountResponse[SupplyOrderGetResponse]:
        """接口英文名：supplyorder_get

        该接口用于查询供货单详情。

        :param supply_order_id: 供货单号。
        :type supply_order_id: str
        :returns: SupplyOrderGetResponse 对象中的 supply_order 表示供货单结构。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[SupplyOrderGetResponse]

        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-order/api_supplyorder_get.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/supplyorder/supplier/get",
            json=SupplyOrderGetRequest(supply_order_id=supply_order_id).to_payload(),
            result_processor=account_response_parser(SupplyOrderGetResponse),
        )

    @validate_request
    def supplyorder_search(
        self, *, search_condition: JSON, page_info: Optional[JSON] = None
    ) -> AccountResponse[SupplyOrderSearchResponse]:
        """接口英文名：supplyorder_search

        该接口用于搜索供货单。

        :param search_condition: 搜索条件。

            - order_id（数值，订单号，非必填，可根据订单号反查供货单）
            - shop_appid（str，商家appid）
            - status（数值，供货单状态，具体枚举值请参考下文）
            - create_time_range（对象，供货单创建时间范围）
            - waybill_id（str，运单号）
            - order_create_time_range（对象，订单下单时间范围）
            - product_code（str，货品编码）
            - spu_name（str，货品名称）
            - shop_appname（str，商家名称）
            - merchant_notes（str，商家备注）
            - update_time_range（对象，供货单更新时间范围）

        :type search_condition: JSON
        :param page_info: 分页参数，上一页请求返回。

            - offset（数值，游标，从0开始）
            - limit（数值）
            - next_key（str）

        :type page_info: Optional[JSON]
        :returns: SupplyOrderSearchResponse 对象，包含 supply_order_id_list、next_page、total、has_more。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[SupplyOrderSearchResponse]

        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-order/api_supplyorder_search.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/supplyorder/supplier/search",
            json=SupplyOrderSearchRequest(
                search_condition=search_condition, page_info=page_info
            ).to_payload(),
            result_processor=account_response_parser(SupplyOrderSearchResponse),
        )
