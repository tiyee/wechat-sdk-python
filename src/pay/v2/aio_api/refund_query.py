# Generated from src/pay/v2/api/refund_query.py by tools/generate_aio_api.py.
from typing import Any, Callable, Optional, Union, overload

import httpx

from ....core.request import validate_request
from ....core.responses import response_parser
from ..._resource import fields
from .._resource import DecodedT, ResultT, V2Resource
from ..models.refund_query import GetRefundRequest, GetRefundResponse


class RefundQueryAPI(V2Resource):
    @overload
    async def get_refund(
        self,
        *,
        refund_id: Optional[str] = None,
        out_refund_no: Optional[str] = None,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: Callable[[DecodedT], ResultT],
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def get_refund(
        self,
        *,
        refund_id: Optional[str] = None,
        out_refund_no: Optional[str] = None,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        result_processor: Callable[[dict[str, Any]], ResultT],
        response_decoder: None = None,
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def get_refund(
        self,
        *,
        refund_id: Optional[str] = None,
        out_refund_no: Optional[str] = None,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: None = None,
        **options: Any,
    ) -> DecodedT: ...
    @overload
    async def get_refund(
        self,
        *,
        refund_id: Optional[str] = None,
        out_refund_no: Optional[str] = None,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        response_decoder: None = None,
        result_processor: None = None,
        **options: Any,
    ) -> GetRefundResponse: ...

    @validate_request
    async def get_refund(
        self,
        *,
        refund_id: Optional[str] = None,
        out_refund_no: Optional[str] = None,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        **options: Any,
    ) -> Union[GetRefundResponse, ResultT, DecodedT]:
        """接口英文名：POST /pay/refundquery

        该接口用于查询退款。

        :param refund_id: 微信退款单号。
        :type refund_id: Optional[str]
        :param out_refund_no: 商户退款单号。
        :type out_refund_no: Optional[str]
        :param transaction_id: 微信支付订单号。
        :type transaction_id: Optional[str]
        :param out_trade_no: 商户订单号。
        :type out_trade_no: Optional[str]
        :param options: 其他业务字段。response_decoder 可自定义解码，result_processor 接收解码结果。
        :type options: Any
        :returns: 默认返回 GetRefundResponse 对象，包含 total_refund_count、transaction_id、total_fee、settlement_total_fee 等字段。明细键名按微信协议附带从 0 开始的序号，XML 字段值为字符串。自定义处理时返回最后一个回调的结果。
        :rtype: Union[GetRefundResponse, ResultT, DecodedT]

        https://pay.weixin.qq.com/doc/v2/merchant/4011939577.md
        """
        if not any((refund_id, out_refund_no, transaction_id, out_trade_no)):
            raise ValueError(
                "Provide a payment identifier: refund_id, out_refund_no, transaction_id, out_trade_no"
            )
        return await self._call(
            "/pay/refundquery",
            fields(
                refund_id=refund_id,
                out_refund_no=out_refund_no,
                transaction_id=transaction_id,
                out_trade_no=out_trade_no,
                **options,
            ),
            asynchronous=True,
            request_model=GetRefundRequest,
            default_processor=response_parser(GetRefundResponse),
        )
