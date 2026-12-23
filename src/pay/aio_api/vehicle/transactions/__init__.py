# Generated from src/pay/api/vehicle/transactions/__init__.py by tools/generate_aio_api.py.
"""微信支付车主服务支付交易接口."""

from .....core.request import validate_request
from .....core.responses import response_parser
from ...._resource import JSON as JSON
from ...._resource import PayResource, segment
from ....models.vehicle.transactions import GetOrderResponse


class TransactionsAPI(PayResource):
    """微信支付车主服务支付交易接口."""

    @validate_request
    async def get_order(self, *, out_trade_no: str) -> GetOrderResponse:
        """接口英文名：GET /v3/vehicle/transactions/out-trade-no/{out_trade_no}.

        该接口用于查询订单。

        Args:
            out_trade_no (str): 商户订单号。

        Returns:
            GetOrderResponse: 包含 sp_mch_id、description、create_time、out_trade_no 等字段。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012534308.md
        """
        return await self._arequest(
            "GET",
            f"/v3/vehicle/transactions/out-trade-no/{segment(out_trade_no)}",
            result_processor=response_parser(GetOrderResponse),
        )
