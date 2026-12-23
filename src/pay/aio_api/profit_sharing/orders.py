# Generated from src/pay/api/profit_sharing/orders.py by tools/generate_aio_api.py.
"""微信支付分账订单接口."""

from ....core.request import parse_query, validate_request
from ....core.responses import response_parser
from ..._resource import PayResource, segment
from ...models.profit_sharing.orders import (
    CreateOrderRequest,
    CreateOrderResponse,
    GetOrderParams,
    GetOrderResponse,
    UnfreezeRequest,
    UnfreezeResponse,
)


class OrdersAPI(PayResource):
    """微信支付分账订单接口."""

    @validate_request
    async def create_order(
        self,
        *,
        transaction_id: str,
        out_order_no: str,
        receivers: list,
        unfreeze_unsplit: bool,
    ) -> CreateOrderResponse:
        """接口英文名：POST /v3/profitsharing/orders.

        该接口用于请求分账。

        Args:
            transaction_id (str): 微信订单号。
            out_order_no (str): 商户分账单号。
            receivers (list): 分账接收方列表。每个接收方的 name 填加密前的值，由 Client 加密后发送。
                每个元素使用以下字段。

                - type（str，分账接收方类型）
                - account（str，分账接收方帐号）
                - name（str，分账个人接收方姓名）
                - amount（int，分账金额）
                - description（str，分账描述）
            unfreeze_unsplit (bool): 是否解冻剩余未分资金。

        Returns:
            CreateOrderResponse: 包含 transaction_id、out_order_no、order_id、state 等字段。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012524936.md
        """
        return await self.client._sensitive_request(
            "POST",
            self._url("/v3/profitsharing/orders"),
            CreateOrderRequest(
                appid=self.client.app_id,
                transaction_id=transaction_id,
                out_order_no=out_order_no,
                receivers=receivers,
                unfreeze_unsplit=unfreeze_unsplit,
            ).to_payload(),
            ("receivers.name",),
            asynchronous=True,
            result_processor=response_parser(CreateOrderResponse),
        )

    @validate_request
    async def get_order(
        self, *, out_order_no: str, transaction_id: str
    ) -> GetOrderResponse:
        """接口英文名：GET /v3/profitsharing/orders/{out_order_no}.

        该接口用于查询分账结果。

        Args:
            out_order_no (str): 商户分账单号。
            transaction_id (str): 微信订单号。

        Returns:
            GetOrderResponse: 包含 transaction_id、out_order_no、order_id、state 等字段。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012525210.md
        """
        return await self._arequest(
            "GET",
            f"/v3/profitsharing/orders/{segment(out_order_no)}",
            params=parse_query(GetOrderParams, {"transaction_id": transaction_id}),
            result_processor=response_parser(GetOrderResponse),
        )

    @validate_request
    async def unfreeze(
        self, *, transaction_id: str, out_order_no: str, description: str
    ) -> UnfreezeResponse:
        """接口英文名：POST /v3/profitsharing/orders/unfreeze.

        该接口用于解冻剩余资金。

        Args:
            transaction_id (str): 微信订单号。
            out_order_no (str): 商户分账单号。
            description (str): 解冻剩余资金描述。

        Returns:
            UnfreezeResponse: 包含 transaction_id、out_order_no、order_id、state 等字段。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012526374.md
        """
        return await self._arequest(
            "POST",
            "/v3/profitsharing/orders/unfreeze",
            json=UnfreezeRequest(
                transaction_id=transaction_id,
                out_order_no=out_order_no,
                description=description,
            ).to_payload(),
            result_processor=response_parser(UnfreezeResponse),
        )
