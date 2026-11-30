from typing import Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.supplier.dropship.dropship_order import (
    DropShipGetRequest,
    DropShipGetResponse,
    DropShipListRequest,
    DropShipListResponse,
    DropShipSearchRequest,
    DropShipSearchResponse,
)


class DropshipOrderAPI(StoreAPI):
    @validate_request
    def dropship_list(
        self,
        *,
        create_time_range: Optional[JSON] = None,
        status: Optional[int] = None,
        shop_appid: Optional[str] = None,
        page_info: Optional[JSON] = None,
        order_id: Optional[str] = None,
        update_time_range: Optional[JSON] = None,
    ) -> AccountResponse[DropShipListResponse]:
        """接口英文名：dropship_list

        该接口用于获取代发单列表。

        :param create_time_range: 代发单创建时间范围。

            - start_time（数值，秒级时间戳（距离end_time不可超过7天））
            - end_time（数值，秒级时间戳（距离start_time不可超过7天））

        :type create_time_range: Optional[JSON]
        :param status: 代发单状态，具体枚举值请参考下文。
        :type status: Optional[int]
        :param shop_appid: 商家appid。
        :type shop_appid: Optional[str]
        :param page_info: 分页参数，上一页请求返回。

            - offset（数值，游标，从0开始）
            - limit（数值）
            - next_key（str）

        :type page_info: Optional[JSON]
        :param order_id: 订单号，非必填，可通过订单号反查代发单。
        :type order_id: Optional[str]
        :param update_time_range: 代发单更新时间范围。

            - start_time（数值，秒级时间戳（距离end_time不可超过7天））
            - end_time（数值，秒级时间戳（距离start_time不可超过7天））

        :type update_time_range: Optional[JSON]
        :returns: DropShipListResponse 对象，包含 ds_order_id_list、next_page、total、has_more。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[DropShipListResponse]

        https://developers.weixin.qq.com/doc/store/supplier/api/dropship/dropship-order/api_dropship_list.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/dropship/supplier/list",
            json=DropShipListRequest(
                create_time_range=create_time_range,
                status=status,
                shop_appid=shop_appid,
                page_info=page_info,
                order_id=order_id,
                update_time_range=update_time_range,
            ).to_payload(),
            result_processor=account_response_parser(DropShipListResponse),
        )

    @validate_request
    def dropship_get(self, *, ds_order_id: str) -> AccountResponse[DropShipGetResponse]:
        """接口英文名：dropship_get

        该接口用于查询代发单详情。

        :param ds_order_id: 代发单号。
        :type ds_order_id: str
        :returns: DropShipGetResponse 对象中的 dropship_order 表示代发单结构。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[DropShipGetResponse]

        https://developers.weixin.qq.com/doc/store/supplier/api/dropship/dropship-order/api_dropship_get.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/dropship/supplier/get",
            json=DropShipGetRequest(ds_order_id=ds_order_id).to_payload(),
            result_processor=account_response_parser(DropShipGetResponse),
        )

    @validate_request
    def dropship_search(
        self, *, search_condition: JSON, page_info: Optional[JSON] = None
    ) -> AccountResponse[DropShipSearchResponse]:
        """接口英文名：dropship_search

        该接口用于搜索代发单。

        :param search_condition: 搜索条件。

            - order_id（数值，订单号，非必填，可根据订单号反查代发单）
            - shop_appid（str，商家appid）
            - status（数值，代发单状态，具体枚举值请参考下文）
            - create_time_range（对象，代发单创建时间范围）
            - waybill_id（str，运单号，只可独立查询）
            - order_create_time_range（对象，订单下单时间范围）
            - product_code（str，商品编码）
            - spu_name（str，商品名称）
            - shop_appname（str，商家名称）
            - merchant_notes（str，商家备注）
            - update_time_range（对象，代发单更新时间范围）

        :type search_condition: JSON
        :param page_info: 分页参数，上一页请求返回。

            - offset（数值，游标，从0开始）
            - limit（数值）
            - next_key（str，分页标识，代替offset，分页性能更优）

        :type page_info: Optional[JSON]
        :returns: DropShipSearchResponse 对象，包含 ds_order_id_list、next_page、total、has_more。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[DropShipSearchResponse]

        https://developers.weixin.qq.com/doc/store/supplier/api/dropship/dropship-order/api_dropship_search.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/dropship/supplier/search",
            json=DropShipSearchRequest(
                search_condition=search_condition, page_info=page_info
            ).to_payload(),
            result_processor=account_response_parser(DropShipSearchResponse),
        )
