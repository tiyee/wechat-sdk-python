from typing import Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.leagueheadsupplier.order import (
    GetOrderListRequest,
    GetOrderListResponse,
    GetOrderRequest,
    GetOrderResponse,
)


class OrderAPI(StoreAPI):
    @validate_request
    def getorder(
        self, *, order_id: int, sku_id: int
    ) -> AccountResponse[GetOrderResponse]:
        """接口英文名：getorder

        该接口用于获取佣金单详情。

        :param order_id: 订单号，可从获取佣金单列表接口获得。
        :type order_id: int
        :param sku_id: 商品skuid，可从获取佣金单列表接口获得。
        :type sku_id: int
        :returns: GetOrderResponse 对象中的 commssion_order 表示佣金单结构。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetOrderResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/order/api_getorder.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/headsupplier/order/get",
            json=GetOrderRequest(order_id=order_id, sku_id=sku_id).to_payload(),
            result_processor=account_response_parser(GetOrderResponse),
        )

    @validate_request
    def getorderlist(
        self,
        *,
        page_size: int,
        appid: Optional[str] = None,
        finder_id: Optional[str] = None,
        next_key: Optional[str] = None,
        create_time_range: Optional[JSON] = None,
        update_time_range: Optional[JSON] = None,
        order_id: Optional[str] = None,
        openfinderid: Optional[str] = None,
        sharer_appid: Optional[str] = None,
    ) -> AccountResponse[GetOrderListResponse]:
        """接口英文名：getorderlist

        该接口用于获取佣金单列表。

        :param page_size: 单页佣金单数（不超过30）。
        :type page_size: int
        :param appid: 佣金单所属小店appid。
        :type appid: Optional[str]
        :param finder_id: 视频号finder_id。
        :type finder_id: Optional[str]
        :param next_key: 由上次请求返回，顺序翻页时需要传入, 会从上次返回的结果往后翻一页。
        :type next_key: Optional[str]
        :param create_time_range: 佣金单创建时间范围，填了佣金单更新时间范围则不填该时间，创建时间和更新时间必填一个。

            - start_time（数值，开始时间，秒级时间戳）
            - end_time（数值，结束时间，秒级时间戳）

        :type create_time_range: Optional[JSON]
        :param update_time_range: 佣金单更新时间范围，填了佣金单创建时间范围则不填该时间，创建时间和更新时间必填一个。

            - start_time（数值，开始时间，秒级时间戳）
            - end_time（数值，结束时间，秒级时间戳）

        :type update_time_range: Optional[JSON]
        :param order_id: 订单ID，填此参数后其他过滤参数无。
        :type order_id: Optional[str]
        :param openfinderid: 视频号openfinderid。
        :type openfinderid: Optional[str]
        :param sharer_appid: 用于查询推客，或者达人平台产生的订单数据。
        :type sharer_appid: Optional[str]
        :returns: GetOrderListResponse 对象，包含 list、next_key、has_more。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetOrderListResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/order/api_getorderlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/headsupplier/order/list/get",
            json=GetOrderListRequest(
                appid=appid,
                finder_id=finder_id,
                page_size=page_size,
                next_key=next_key,
                create_time_range=create_time_range,
                update_time_range=update_time_range,
                order_id=order_id,
                openfinderid=openfinderid,
                sharer_appid=sharer_appid,
            ).to_payload(),
            result_processor=account_response_parser(GetOrderListResponse),
        )
