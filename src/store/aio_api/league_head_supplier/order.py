# Generated from src/store/api/league_head_supplier/order.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import JSON, renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.store.aio_api._api import StoreAPI
from wechat_sdk.store.models.league_head_supplier.order import (
    GetOrderListRequest,
    GetOrderListResponse,
    GetOrderRequest,
    GetOrderResponse,
)


class OrderAPI(StoreAPI):
    @validate_request
    async def get_order(self, *, order_id: int, sku_id: int) -> GetOrderResponse:
        """接口英文名：getorder

        该接口用于获取佣金单详情。

        :param order_id: 订单号，可从获取佣金单列表接口获得。
        :type order_id: int
        :param sku_id: 商品skuid，可从获取佣金单列表接口获得。
        :type sku_id: int
        :returns: GetOrderResponse 对象中的 commssion_order 表示佣金单结构。
        :rtype: GetOrderResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/order/api_getorder.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/order/get",
            json=GetOrderRequest(order_id=order_id, sku_id=sku_id).to_payload(),
            result_processor=response_parser(GetOrderResponse),
        )

    @renamed_keywords(
        appid="app_id", openfinderid="open_finder_id", sharer_appid="sharer_app_id"
    )
    @validate_request
    async def get_order_list(
        self,
        *,
        page_size: int,
        app_id: Optional[str] = None,
        finder_id: Optional[str] = None,
        next_key: Optional[str] = None,
        create_time_range: Optional[JSON] = None,
        update_time_range: Optional[JSON] = None,
        order_id: Optional[str] = None,
        open_finder_id: Optional[str] = None,
        sharer_app_id: Optional[str] = None,
    ) -> GetOrderListResponse:
        """接口英文名：getorderlist

        该接口用于获取佣金单列表。

        :param page_size: 单页佣金单数（不超过30）。
        :type page_size: int
        :param app_id: 佣金单所属小店appid。
        :type app_id: Optional[str]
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
        :param open_finder_id: 视频号openfinderid。
        :type open_finder_id: Optional[str]
        :param sharer_app_id: 用于查询推客，或者达人平台产生的订单数据。
        :type sharer_app_id: Optional[str]
        :returns: GetOrderListResponse 对象，包含 list、next_key、has_more。
        :rtype: GetOrderListResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/order/api_getorderlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/order/list/get",
            json=GetOrderListRequest(
                appid=app_id,
                finder_id=finder_id,
                page_size=page_size,
                next_key=next_key,
                create_time_range=create_time_range,
                update_time_range=update_time_range,
                order_id=order_id,
                openfinderid=open_finder_id,
                sharer_appid=sharer_app_id,
            ).to_payload(),
            result_processor=response_parser(GetOrderListResponse),
        )
