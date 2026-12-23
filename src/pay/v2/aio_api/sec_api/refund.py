# Generated from src/pay/v2/api/sec_api/refund.py by tools/generate_aio_api.py.
"""微信支付 V2 退款申请接口."""

from typing import Any, Callable, Optional, Union, overload

import httpx

from .....core.request import validate_request
from .....core.responses import response_parser
from ...._resource import fields
from ..._resource import DecodedT, ResultT, V2Resource
from ...models.sec_api.refund import CreateRefundRequest, CreateRefundResponse


class RefundAPI(V2Resource):
    """微信支付 V2 退款申请接口."""

    @overload
    async def create_refund(
        self,
        *,
        out_refund_no: str,
        total_fee: Union[int, str],
        refund_fee: Union[int, str],
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: Callable[[DecodedT], ResultT],
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def create_refund(
        self,
        *,
        out_refund_no: str,
        total_fee: Union[int, str],
        refund_fee: Union[int, str],
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        result_processor: Callable[[dict[str, Any]], ResultT],
        response_decoder: None = None,
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def create_refund(
        self,
        *,
        out_refund_no: str,
        total_fee: Union[int, str],
        refund_fee: Union[int, str],
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: None = None,
        **options: Any,
    ) -> DecodedT: ...
    @overload
    async def create_refund(
        self,
        *,
        out_refund_no: str,
        total_fee: Union[int, str],
        refund_fee: Union[int, str],
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        response_decoder: None = None,
        result_processor: None = None,
        **options: Any,
    ) -> CreateRefundResponse: ...

    @validate_request
    async def create_refund(
        self,
        *,
        out_refund_no: str,
        total_fee: Union[int, str],
        refund_fee: Union[int, str],
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        **options: Any,
    ) -> Union[CreateRefundResponse, ResultT, DecodedT]:
        """接口英文名：POST /secapi/pay/refund.

        该接口用于申请退款。

        Args:
            out_refund_no (str): 商户退款单号。
            total_fee (Union[int, str]): 订单金额。
            refund_fee (Union[int, str]): 退款金额。
            transaction_id (Optional[str]): 微信支付订单号。
            out_trade_no (Optional[str]): 商户订单号。
            **options (Any): 其他业务字段。response_decoder 可自定义解码，result_processor 接收解码结果。

        Returns:
            Union[CreateRefundResponse, ResultT, DecodedT]: 默认返回 CreateRefundResponse 对象，包含 transaction_id、refund_id、refund_fee、settlement_refund_fee 等字段。明细键名按微信协议附带从 0 开始的序号，XML 字段值为字符串。自定义处理时返回最后一个回调的结果。

        Notes:
            https://pay.weixin.qq.com/doc/v2/merchant/4011937624.md
        """
        if not any((transaction_id, out_trade_no)):
            raise ValueError(
                "Provide a payment identifier: transaction_id, out_trade_no"
            )
        return await self._call(
            "/secapi/pay/refund",
            fields(
                out_refund_no=out_refund_no,
                total_fee=total_fee,
                refund_fee=refund_fee,
                transaction_id=transaction_id,
                out_trade_no=out_trade_no,
                **options,
            ),
            asynchronous=True,
            request_model=CreateRefundRequest,
            default_processor=response_parser(CreateRefundResponse),
        )
