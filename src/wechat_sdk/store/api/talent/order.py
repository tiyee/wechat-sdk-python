from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.talent.order import (
    GetOrderDetailRequest,
    GetOrderDetailResponse,
    GetOrderListRequest,
    GetOrderListResponse,
)


class OrderAPI(StoreAPI):
    @validate_request
    def get_order_list(
        self,
        *,
        page_size: int,
        create_time_gt: Optional[int] = None,
        create_time_lt: Optional[int] = None,
        order_id: Optional[str] = None,
        spu_id: Optional[str] = None,
        update_time_gt: Optional[int] = None,
        update_time_lt: Optional[int] = None,
        next_key: Optional[str] = None,
    ) -> AccountResponse[GetOrderListResponse]:
        """接口英文名：get_order_list

        该接口用于获取佣金单列表。

        :param page_size: 单页佣金单数（不超过10）。
        :type page_size: int
        :param create_time_gt: 佣金单创建时间范围之开始时间【和更新时间范围二选一】。
        :type create_time_gt: Optional[int]
        :param create_time_lt: 佣金单创建时间范围之结束时间【和更新时间范围二选一】。
        :type create_time_lt: Optional[int]
        :param order_id: 订单 ID 过滤。
        :type order_id: Optional[str]
        :param spu_id: 商品 id 过滤。
        :type spu_id: Optional[str]
        :param update_time_gt: 佣金单更新时间范围之开始时间【和创建时间范围二选一】。
        :type update_time_gt: Optional[int]
        :param update_time_lt: 佣金单更新时间范围之结束时间【和创建时间范围二选一】。
        :type update_time_lt: Optional[int]
        :param next_key: 由上次请求返回，顺序翻页时需要传入, 会从上次返回的结果往后翻一页。
        :type next_key: Optional[str]
        :returns: GetOrderListResponse 对象，包含 order_list、has_more、next_key。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetOrderListResponse]

        https://developers.weixin.qq.com/doc/store/talent/openapi/order/api_get_order_list.md
        """
        return self._request(
            "POST",
            "/channels/ec/talent/get_order_list",
            json=GetOrderListRequest(
                create_time_gt=create_time_gt,
                create_time_lt=create_time_lt,
                order_id=order_id,
                spu_id=spu_id,
                update_time_gt=update_time_gt,
                update_time_lt=update_time_lt,
                page_size=page_size,
                next_key=next_key,
            ).to_payload(),
            result_processor=account_response_parser(GetOrderListResponse),
        )

    @validate_request
    def get_order_detail(
        self, *, order_id: str, sku_id: str, special_id: Optional[str] = None
    ) -> AccountResponse[GetOrderDetailResponse]:
        """接口英文名：get_order_detail

        该接口用于获取佣金单详情。

        :param order_id: 订单号，可从获取佣金单列表接口获得。
        :type order_id: str
        :param sku_id: 商品skuid，可从获取佣金单列表接口获得。
        :type sku_id: str
        :param special_id: 订单额外参数【在订单列表里面返回的参数回传】。
        :type special_id: Optional[str]
        :returns: GetOrderDetailResponse 对象，包含 base_info、commission_info、channel_info、promotion_head_supplier_info 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetOrderDetailResponse]

        https://developers.weixin.qq.com/doc/store/talent/openapi/order/api_get_order_detail.md
        """
        return self._request(
            "POST",
            "/channels/ec/talent/get_order_detail",
            json=GetOrderDetailRequest(
                order_id=order_id, sku_id=sku_id, special_id=special_id
            ).to_payload(),
            result_processor=account_response_parser(GetOrderDetailResponse),
        )
