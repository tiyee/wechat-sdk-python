# Generated from src/channels/api/local_life/purchasing.py by tools/generate_aio_api.py.
from wechat_sdk.channels.aio_api._api import ChannelsAPI
from wechat_sdk.channels.models.local_life.purchasing import (
    GetOrderRequest,
    GetOrderResponse,
)
from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser


class PurchasingAPI(ChannelsAPI):
    @validate_request
    async def get_order(self, *, order_id: str) -> GetOrderResponse:
        """接口英文名：getorder

        该接口用于获取订单详情。

        :param order_id: 订单 ID，可通过 获取订单列表 接口获取。
        :type order_id: str
        :returns: GetOrderResponse 对象中的 order 表示订单结构。
        :rtype: GetOrderResponse

        https://developers.weixin.qq.com/doc/channels/api/locallife/purchasing/api_getorder.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/order/get",
            json=GetOrderRequest(order_id=order_id).to_payload(),
            result_processor=response_parser(GetOrderResponse),
        )
