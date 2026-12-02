# Generated from src/pay/v2/api/sec_api/__init__.py by tools/generate_aio_api.py.
from typing import Any, Callable, Optional, Union, overload

import httpx

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import JSON as JSON
from wechat_sdk.pay._resource import fields
from wechat_sdk.pay.v2._resource import DecodedT, ResultT, V2Resource
from wechat_sdk.pay.v2.models.sec_api import ReverseResponse

from .refund import RefundAPI


class SecApiAPI(V2Resource):
    def _init_children(self) -> None:
        self.refund = RefundAPI(self.client)

    @overload
    async def reverse(
        self,
        *,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: Callable[[DecodedT], ResultT],
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def reverse(
        self,
        *,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        result_processor: Callable[[dict[str, Any]], ResultT],
        response_decoder: None = None,
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def reverse(
        self,
        *,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: None = None,
        **options: Any,
    ) -> DecodedT: ...
    @overload
    async def reverse(
        self,
        *,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        response_decoder: None = None,
        result_processor: None = None,
        **options: Any,
    ) -> ReverseResponse: ...

    @validate_request
    async def reverse(
        self,
        *,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        **options: Any,
    ) -> Union[ReverseResponse, ResultT, DecodedT]:
        """接口英文名：POST /secapi/pay/reverse

        该接口用于撤销订单。

        :param transaction_id: 微信订单号。
        :type transaction_id: Optional[str]
        :param out_trade_no: 商户订单号。
        :type out_trade_no: Optional[str]
        :param options: 其他业务字段。response_decoder 可自定义解码，result_processor 接收解码结果。
        :type options: Any
        :returns: 默认返回 ReverseResponse 对象，其中的 recall 表示是否重调。自定义处理时返回最后一个回调的结果。
        :rtype: Union[ReverseResponse, ResultT, DecodedT]

        https://pay.weixin.qq.com/doc/v2/merchant/4011937361.md
        """
        if not any((transaction_id, out_trade_no)):
            raise ValueError(
                "Provide a payment identifier: transaction_id, out_trade_no"
            )
        return await self._call(
            "/secapi/pay/reverse",
            fields(transaction_id=transaction_id, out_trade_no=out_trade_no, **options),
            asynchronous=True,
            default_processor=response_parser(ReverseResponse),
        )
