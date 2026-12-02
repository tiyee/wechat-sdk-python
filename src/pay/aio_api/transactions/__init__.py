# Generated from src/pay/api/transactions/__init__.py by tools/generate_aio_api.py.
from functools import partial
from typing import Optional

from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import JSON as JSON
from wechat_sdk.pay._resource import PayResource, one_id, segment
from wechat_sdk.pay._resource import fields as fields
from wechat_sdk.pay._resource import query as query
from wechat_sdk.pay.models.transactions import (
    CloseOrderRequest,
    EmptyResponse,
    GetOrderParams,
    GetOrderResponse,
)

from .app import AppAPI
from .h5 import H5API
from .jsapi import JsapiAPI
from .native import NativeAPI


class TransactionsAPI(PayResource):
    def _init_children(self) -> None:
        self.app = AppAPI(self.client)
        self.h5 = H5API(self.client)
        self.jsapi = JsapiAPI(self.client)
        self.native = NativeAPI(self.client)

    @validate_request
    async def get_order(
        self,
        *,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
    ) -> GetOrderResponse:
        """接口英文名：GET /v3/pay/transactions/id/{transaction_id}

        该接口用于按微信支付订单号或商户订单号查询普通支付订单。

        :param transaction_id: 微信支付订单号。
        :type transaction_id: Optional[str]
        :param out_trade_no: 商户订单号，与 transaction_id 二选一。
        :type out_trade_no: Optional[str]
        :returns: GetOrderResponse 对象。订单的 trade_state 和商户订单号。付款人信息在 payer 中，amount 内的金额以分为单位。
        :rtype: GetOrderResponse
        :raises ValueError: 未指定订单号、同时指定两种订单号或传入空标识。

        https://pay.weixin.qq.com/doc/v3/merchant/4012791858.md
        传入 out_trade_no 时使用 GET /v3/pay/transactions/out-trade-no/{out_trade_no}。
        https://pay.weixin.qq.com/doc/v3/merchant/4012791859.md
        """
        selected = one_id(transaction_id=transaction_id, out_trade_no=out_trade_no)
        if "transaction_id" in selected:
            path = f"/v3/pay/transactions/id/{segment(transaction_id)}"
            processor = response_parser(GetOrderResponse)
        else:
            path = f"/v3/pay/transactions/out-trade-no/{segment(out_trade_no)}"
            processor = partial(
                GetOrderResponse.model_validate,
                context={"allow_missing_device_id": True},
            )
        return await self._arequest(
            "GET",
            path,
            params=parse_query(GetOrderParams, {"mchid": self.client.merchant.mchid}),
            result_processor=processor,
        )

    @validate_request
    async def close_order(
        self,
        *,
        out_trade_no: str,
    ) -> EmptyResponse:
        """接口英文名：POST /v3/pay/transactions/out-trade-no/{out_trade_no}/close

        该接口用于按商户订单号关闭尚未支付的普通支付订单。

        :param out_trade_no: 商户订单号。
        :type out_trade_no: str
        :returns: EmptyResponse 对象。微信支付成功响应没有包体。
        :rtype: EmptyResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012791860.md
        """
        return await self._arequest(
            "POST",
            f"/v3/pay/transactions/out-trade-no/{segment(out_trade_no)}/close",
            json=CloseOrderRequest(mchid=self.client.merchant.mchid).to_payload(),
            result_processor=response_parser(EmptyResponse),
        )
