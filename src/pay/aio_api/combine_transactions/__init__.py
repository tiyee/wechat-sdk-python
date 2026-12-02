# Generated from src/pay/api/combine_transactions/__init__.py by tools/generate_aio_api.py.
from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import JSON as JSON
from wechat_sdk.pay._resource import PayResource, segment
from wechat_sdk.pay._resource import fields as fields
from wechat_sdk.pay.models.combine_transactions import (
    CloseOrderRequest,
    EmptyResponse,
    GetOrderResponse,
)

from .app import AppAPI
from .h5 import H5API
from .jsapi import JsapiAPI
from .native import NativeAPI


class CombineTransactionsAPI(PayResource):
    def _init_children(self) -> None:
        self.app = AppAPI(self.client)
        self.h5 = H5API(self.client)
        self.jsapi = JsapiAPI(self.client)
        self.native = NativeAPI(self.client)

    @validate_request
    async def get_order(self, *, combine_out_trade_no: str) -> GetOrderResponse:
        """接口英文名：GET /v3/combine-transactions/out-trade-no/{combine_out_trade_no}

        该接口用于查询合单订单。

        :param combine_out_trade_no: 合单商户订单号。
        :type combine_out_trade_no: str
        :returns: GetOrderResponse 对象，包含 combine_app_id、combine_mch_id、combine_payer_info、sub_orders 等字段。
        :rtype: GetOrderResponse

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
        """接口英文名：POST /v3/combine-transactions/out-trade-no/{combine_out_trade_no}/close

        该接口用于关闭合单订单。

        :param combine_out_trade_no: 合单商户订单号。
        :type combine_out_trade_no: str
        :param sub_orders: 商品单信息。
            每个元素使用以下字段。

            - mchid（str，商品单商户号）
            - out_trade_no（str，商品单商户订单号）

        :type sub_orders: list
        :returns: EmptyResponse 对象。微信支付成功响应没有包体。
        :rtype: EmptyResponse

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
