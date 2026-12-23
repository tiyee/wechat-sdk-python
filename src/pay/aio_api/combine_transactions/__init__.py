# Generated from src/pay/api/combine_transactions/__init__.py by tools/generate_aio_api.py.
"""微信支付合单支付接口."""

from ....core.request import validate_request
from ....core.responses import response_parser
from ..._resource import JSON as JSON
from ..._resource import PayResource, segment
from ..._resource import fields as fields
from ...models.combine_transactions import (
    CloseOrderRequest,
    EmptyResponse,
    GetOrderResponse,
)


class CombineTransactionsAPI(PayResource):
    """微信支付合单支付接口."""

    @validate_request
    async def get_order(self, *, combine_out_trade_no: str) -> GetOrderResponse:
        """接口英文名：GET /v3/combine-transactions/out-trade-no/{combine_out_trade_no}.

        该接口用于查询合单订单。

        Args:
            combine_out_trade_no (str): 合单商户订单号。

        Returns:
            GetOrderResponse: 包含 combine_app_id、combine_mch_id、combine_payer_info、sub_orders 等字段。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4013421222.md
        """
        return await self._arequest(
            "GET",
            f"/v3/combine-transactions/out-trade-no/{segment(combine_out_trade_no)}",
            result_processor=response_parser(GetOrderResponse),
        )

    @validate_request
    async def close_order(
        self, *, combine_out_trade_no: str, sub_orders: list
    ) -> EmptyResponse:
        """接口英文名：POST /v3/combine-transactions/out-trade-no/{combine_out_trade_no}/close.

        该接口用于关闭合单订单。

        Args:
            combine_out_trade_no (str): 合单商户订单号。
            sub_orders (list): 商品单信息。
                每个元素使用以下字段。

                - mchid（str，商品单商户号）
                - out_trade_no（str，商品单商户订单号）

        Returns:
            EmptyResponse: 微信支付成功响应没有包体。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4013421225.md
        """
        return await self._arequest(
            "POST",
            f"/v3/combine-transactions/out-trade-no/{segment(combine_out_trade_no)}/close",
            json=CloseOrderRequest(
                combine_appid=self.client._require_credential("app_id"),
                sub_orders=sub_orders,
            ).to_payload(),
            result_processor=response_parser(EmptyResponse),
        )
