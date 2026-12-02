# Generated from src/pay/api/profit_sharing/orders.py by tools/generate_aio_api.py.
from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import PayResource, segment
from wechat_sdk.pay.models.profit_sharing.orders import (
    CreateOrderRequest,
    CreateOrderResponse,
    GetOrderParams,
    GetOrderResponse,
    UnfreezeRequest,
    UnfreezeResponse,
)


class OrdersAPI(PayResource):
    @validate_request
    async def create_order(
        self,
        *,
        transaction_id: str,
        out_order_no: str,
        receivers: list,
        unfreeze_unsplit: bool,
    ) -> CreateOrderResponse:
        """接口英文名：POST /v3/profitsharing/orders

        该接口用于请求分账。

        :param transaction_id: 微信订单号。
        :type transaction_id: str
        :param out_order_no: 商户分账单号。
        :type out_order_no: str
        :param receivers: 分账接收方列表。
            每个元素使用以下字段。

            - type（str，分账接收方类型）
            - account（str，分账接收方帐号）
            - name（str，分账个人接收方姓名）
            - amount（int，分账金额）
            - description（str，分账描述）

        :type receivers: list
        :param unfreeze_unsplit: 是否解冻剩余未分资金。
        :type unfreeze_unsplit: bool
        :returns: CreateOrderResponse 对象，包含 transaction_id、out_order_no、order_id、state 等字段。
        :rtype: CreateOrderResponse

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
        """接口英文名：GET /v3/profitsharing/orders/{out_order_no}

        该接口用于查询分账结果。

        :param out_order_no: 商户分账单号。
        :type out_order_no: str
        :param transaction_id: 微信订单号。
        :type transaction_id: str
        :returns: GetOrderResponse 对象，包含 transaction_id、out_order_no、order_id、state 等字段。
        :rtype: GetOrderResponse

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
        """接口英文名：POST /v3/profitsharing/orders/unfreeze

        该接口用于解冻剩余资金。

        :param transaction_id: 微信订单号。
        :type transaction_id: str
        :param out_order_no: 商户分账单号。
        :type out_order_no: str
        :param description: 解冻剩余资金描述。
        :type description: str
        :returns: UnfreezeResponse 对象，包含 transaction_id、out_order_no、order_id、state 等字段。
        :rtype: UnfreezeResponse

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
