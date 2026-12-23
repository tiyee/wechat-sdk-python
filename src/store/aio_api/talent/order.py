# Generated from src/store/api/talent/order.py by tools/generate_aio_api.py.
"""微信小店达人订单接口."""

from typing import Optional

from ....core.request import validate_request
from ....core.responses import response_parser
from ...models.talent.order import (
    GetOrderDetailRequest,
    GetOrderDetailResponse,
    GetOrderListRequest,
    GetOrderListResponse,
)
from .._api import StoreAPI


class OrderAPI(StoreAPI):
    """微信小店达人订单接口."""

    @validate_request
    async def get_order_list(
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
    ) -> GetOrderListResponse:
        """接口英文名：get_order_list.

        该接口用于获取佣金单列表。

        Args:
            page_size (int): 单页佣金单数（不超过10）。
            create_time_gt (Optional[int]): 佣金单创建时间范围之开始时间【和更新时间范围二选一】。
            create_time_lt (Optional[int]): 佣金单创建时间范围之结束时间【和更新时间范围二选一】。
            order_id (Optional[str]): 订单 ID 过滤。
            spu_id (Optional[str]): 商品 id 过滤。
            update_time_gt (Optional[int]): 佣金单更新时间范围之开始时间【和创建时间范围二选一】。
            update_time_lt (Optional[int]): 佣金单更新时间范围之结束时间【和创建时间范围二选一】。
            next_key (Optional[str]): 由上次请求返回，顺序翻页时需要传入, 会从上次返回的结果往后翻一页。

        Returns:
            GetOrderListResponse: 包含 order_list、has_more、next_key。

        Notes:
            https://developers.weixin.qq.com/doc/store/talent/openapi/order/api_get_order_list.md
        """
        return await self._arequest(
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
            result_processor=response_parser(GetOrderListResponse),
        )

    @validate_request
    async def get_order_detail(
        self, *, order_id: str, sku_id: str, special_id: Optional[str] = None
    ) -> GetOrderDetailResponse:
        """接口英文名：get_order_detail.

        该接口用于获取佣金单详情。

        Args:
            order_id (str): 订单号，可从获取佣金单列表接口获得。
            sku_id (str): 商品skuid，可从获取佣金单列表接口获得。
            special_id (Optional[str]): 订单额外参数【在订单列表里面返回的参数回传】。

        Returns:
            GetOrderDetailResponse: 包含 base_info、commission_info、channel_info、promotion_head_supplier_info 等字段。

        Notes:
            https://developers.weixin.qq.com/doc/store/talent/openapi/order/api_get_order_detail.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/talent/get_order_detail",
            json=GetOrderDetailRequest(
                order_id=order_id, sku_id=sku_id, special_id=special_id
            ).to_payload(),
            result_processor=response_parser(GetOrderDetailResponse),
        )
