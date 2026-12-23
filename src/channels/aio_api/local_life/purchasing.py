# Generated from src/channels/api/local_life/purchasing.py by tools/generate_aio_api.py.
"""视频号本地生活团购订单接口."""

from ....core.request import validate_request
from ....core.responses import response_parser
from ...models.local_life.purchasing import (
    GetOrderRequest,
    GetOrderResponse,
)
from .._api import ChannelsAPI


class PurchasingAPI(ChannelsAPI):
    """视频号本地生活团购订单接口."""

    @validate_request
    async def get_order(self, *, order_id: str) -> GetOrderResponse:
        """接口英文名：getorder.

        该接口用于获取订单详情。

        Args:
            order_id (str): 订单 ID，可通过 获取订单列表 接口获取。

        Returns:
            GetOrderResponse: order 表示订单结构。

        Notes:
            https://developers.weixin.qq.com/doc/channels/api/locallife/purchasing/api_getorder.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/order/get",
            json=GetOrderRequest(order_id=order_id).to_payload(),
            result_processor=response_parser(GetOrderResponse),
        )
