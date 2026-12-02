# Generated from src/pay/api/vehicle/transactions/__init__.py by tools/generate_aio_api.py.
from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import JSON as JSON
from wechat_sdk.pay._resource import PayResource, segment
from wechat_sdk.pay.models.vehicle.transactions import GetOrderResponse

from .parking import ParkingAPI


class TransactionsAPI(PayResource):
    def _init_children(self) -> None:
        self.parking = ParkingAPI(self.client)

    @validate_request
    async def get_order(self, *, out_trade_no: str) -> GetOrderResponse:
        """接口英文名：GET /v3/vehicle/transactions/out-trade-no/{out_trade_no}

        该接口用于查询订单。

        :param out_trade_no: 商户订单号。
        :type out_trade_no: str
        :returns: GetOrderResponse 对象，包含 sp_mch_id、description、create_time、out_trade_no 等字段。
        :rtype: GetOrderResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012534308.md
        """
        return await self._arequest(
            "GET",
            f"/v3/vehicle/transactions/out-trade-no/{segment(out_trade_no)}",
            result_processor=response_parser(GetOrderResponse),
        )
