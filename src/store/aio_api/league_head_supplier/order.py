# Generated from src/store/api/league_head_supplier/order.py by tools/generate_aio_api.py.
"""微信小店团长与供货商订单接口."""

from typing import Optional

from ....core.request import JSON, renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.league_head_supplier.order import (
    GetOrderListRequest,
    GetOrderListResponse,
    GetOrderRequest,
    GetOrderResponse,
)
from .._api import StoreAPI


class OrderAPI(StoreAPI):
    """微信小店团长与供货商订单接口."""

    @validate_request
    async def get_order(self, *, order_id: int, sku_id: int) -> GetOrderResponse:
        """接口英文名：getorder.

        该接口用于获取佣金单详情。

        Args:
            order_id (int): 订单号，可从获取佣金单列表接口获得。
            sku_id (int): 商品skuid，可从获取佣金单列表接口获得。

        Returns:
            GetOrderResponse: commssion_order 表示佣金单结构。

        Notes:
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
        """接口英文名：getorderlist.

        该接口用于获取佣金单列表。

        Args:
            page_size (int): 单页佣金单数（不超过30）。
            app_id (Optional[str]): 佣金单所属小店appid。
            finder_id (Optional[str]): 视频号finder_id。
            next_key (Optional[str]): 由上次请求返回，顺序翻页时需要传入, 会从上次返回的结果往后翻一页。
            create_time_range (Optional[JSON]): 佣金单创建时间范围，填了佣金单更新时间范围则不填该时间，创建时间和更新时间必填一个。

                - start_time（数值，开始时间，秒级时间戳）
                - end_time（数值，结束时间，秒级时间戳）
            update_time_range (Optional[JSON]): 佣金单更新时间范围，填了佣金单创建时间范围则不填该时间，创建时间和更新时间必填一个。

                - start_time（数值，开始时间，秒级时间戳）
                - end_time（数值，结束时间，秒级时间戳）
            order_id (Optional[str]): 订单ID，填此参数后其他过滤参数无。
            open_finder_id (Optional[str]): 视频号openfinderid。
            sharer_app_id (Optional[str]): 用于查询推客，或者达人平台产生的订单数据。

        Returns:
            GetOrderListResponse: 包含 list、next_key、has_more。

        Notes:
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
