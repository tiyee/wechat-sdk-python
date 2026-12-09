# Generated from src/pay/v2/api/order_query.py by tools/generate_aio_api.py.
from typing import Any, Callable, Optional, Union, overload

import httpx

from ....core.request import validate_request
from ....core.responses import response_parser
from ..._resource import fields
from .._resource import DecodedT, ResultT, V2Resource
from ..models.order_query import GetOrderRequest, GetOrderResponse


class OrderQueryAPI(V2Resource):
    @overload
    async def get_order(
        self,
        *,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: Callable[[DecodedT], ResultT],
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def get_order(
        self,
        *,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        result_processor: Callable[[dict[str, Any]], ResultT],
        response_decoder: None = None,
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def get_order(
        self,
        *,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: None = None,
        **options: Any,
    ) -> DecodedT: ...
    @overload
    async def get_order(
        self,
        *,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        response_decoder: None = None,
        result_processor: None = None,
        **options: Any,
    ) -> GetOrderResponse: ...

    @validate_request
    async def get_order(
        self,
        *,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        **options: Any,
    ) -> Union[GetOrderResponse, ResultT, DecodedT]:
        """接口英文名：POST /pay/orderquery

        该接口用于查询订单。

        :param transaction_id: 微信支付订单号，与 out_trade_no 二选一；微信建议优先使用此编号。
        :type transaction_id: Optional[str]
        :param out_trade_no: 商户系统中的订单号，与 transaction_id 二选一。
        :type out_trade_no: Optional[str]
        :param options: 其他业务字段。response_decoder 可自定义解码，result_processor 接收解码结果。
        :type options: Any
        :returns: 默认返回 GetOrderResponse 对象，trade_state（str）表示订单的交易状态，例如 SUCCESS 为支付成功、NOTPAY 为未支付、USERPAYING 为用户支付中。明细键名按微信协议附带从 0 开始的序号，XML 字段值为字符串。自定义处理时返回最后一个回调的结果。
        :rtype: Union[GetOrderResponse, ResultT, DecodedT]

        https://pay.weixin.qq.com/doc/v2/merchant/4011937320.md
        """
        if not any((transaction_id, out_trade_no)):
            raise ValueError(
                "Provide a payment identifier: transaction_id, out_trade_no"
            )
        return await self._call(
            "/pay/orderquery",
            fields(transaction_id=transaction_id, out_trade_no=out_trade_no, **options),
            asynchronous=True,
            request_model=GetOrderRequest,
            default_processor=response_parser(GetOrderResponse),
        )
