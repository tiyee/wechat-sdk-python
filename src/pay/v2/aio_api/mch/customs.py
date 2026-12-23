# Generated from src/pay/v2/api/mch/customs.py by tools/generate_aio_api.py.
"""微信支付 V2 商户报关接口."""

from typing import Any, Callable, Optional, Union, overload

import httpx

from .....core.request import validate_request
from .....core.responses import response_parser
from ...._resource import fields
from ..._resource import DecodedT, ResultT, V2Resource
from ...models.mch.customs import (
    CustomDeclareOrderRequest,
    CustomDeclareOrderResponse,
    CustomDeclareQueryRequest,
    CustomDeclareQueryResponse,
)


class CustomsAPI(V2Resource):
    """微信支付 V2 商户报关接口."""

    @overload
    async def custom_declare_order(
        self,
        *,
        transaction_id: str,
        customs: str,
        mch_customs_no: Optional[str] = None,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: Callable[[DecodedT], ResultT],
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def custom_declare_order(
        self,
        *,
        transaction_id: str,
        customs: str,
        mch_customs_no: Optional[str] = None,
        result_processor: Callable[[dict[str, Any]], ResultT],
        response_decoder: None = None,
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def custom_declare_order(
        self,
        *,
        transaction_id: str,
        customs: str,
        mch_customs_no: Optional[str] = None,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: None = None,
        **options: Any,
    ) -> DecodedT: ...
    @overload
    async def custom_declare_order(
        self,
        *,
        transaction_id: str,
        customs: str,
        mch_customs_no: Optional[str] = None,
        response_decoder: None = None,
        result_processor: None = None,
        **options: Any,
    ) -> CustomDeclareOrderResponse: ...

    @validate_request
    async def custom_declare_order(
        self,
        *,
        transaction_id: str,
        customs: str,
        mch_customs_no: Optional[str] = None,
        **options: Any,
    ) -> Union[CustomDeclareOrderResponse, ResultT, DecodedT]:
        """接口英文名：POST /cgi-bin/mch/customs/customdeclareorder.

        该接口用于提交报关。

        Args:
            transaction_id (str): 微信支付订单号。
            customs (str): 海关。
            mch_customs_no (Optional[str]): 商户海关备案号。
            **options (Any): 其他业务字段。response_decoder 可自定义解码，result_processor 接收解码结果。

        Returns:
            Union[CustomDeclareOrderResponse, ResultT, DecodedT]: 默认返回 CustomDeclareOrderResponse 对象，包含 state、transaction_id、sub_order_no、sub_order_id 等字段。自定义处理时返回最后一个回调的结果。

        Notes:
            https://pay.weixin.qq.com/doc/v2/merchant/4011985151.md
        """
        return await self._call(
            "/cgi-bin/mch/customs/customdeclareorder",
            fields(
                transaction_id=transaction_id,
                customs=customs,
                mch_customs_no=mch_customs_no,
                **options,
            ),
            asynchronous=True,
            request_model=CustomDeclareOrderRequest,
            default_processor=response_parser(CustomDeclareOrderResponse),
        )

    @overload
    async def custom_declare_query(
        self,
        *,
        customs: str,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        sub_order_no: Optional[str] = None,
        sub_order_id: Optional[str] = None,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: Callable[[DecodedT], ResultT],
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def custom_declare_query(
        self,
        *,
        customs: str,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        sub_order_no: Optional[str] = None,
        sub_order_id: Optional[str] = None,
        result_processor: Callable[[dict[str, Any]], ResultT],
        response_decoder: None = None,
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def custom_declare_query(
        self,
        *,
        customs: str,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        sub_order_no: Optional[str] = None,
        sub_order_id: Optional[str] = None,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: None = None,
        **options: Any,
    ) -> DecodedT: ...
    @overload
    async def custom_declare_query(
        self,
        *,
        customs: str,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        sub_order_no: Optional[str] = None,
        sub_order_id: Optional[str] = None,
        response_decoder: None = None,
        result_processor: None = None,
        **options: Any,
    ) -> CustomDeclareQueryResponse: ...

    @validate_request
    async def custom_declare_query(
        self,
        *,
        customs: str,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        sub_order_no: Optional[str] = None,
        sub_order_id: Optional[str] = None,
        **options: Any,
    ) -> Union[CustomDeclareQueryResponse, ResultT, DecodedT]:
        """接口英文名：POST /cgi-bin/mch/customs/customdeclarequery.

        该接口用于查询报关。

        Args:
            customs (str): 海关。
            transaction_id (Optional[str]): 微信支付订单号。
            out_trade_no (Optional[str]): 商户订单号。
            sub_order_no (Optional[str]): 商户子订单号。
            sub_order_id (Optional[str]): 微信子订单号。
            **options (Any): 其他业务字段。response_decoder 可自定义解码，result_processor 接收解码结果。

        Returns:
            Union[CustomDeclareQueryResponse, ResultT, DecodedT]: 默认返回 CustomDeclareQueryResponse 对象，包含 transaction_id、count、verify_department、verify_department_trade_id。明细键名按微信协议附带从 0 开始的序号，XML 字段值为字符串。自定义处理时返回最后一个回调的结果。

        Notes:
            https://pay.weixin.qq.com/doc/v2/merchant/4011985273.md
        """
        if not any((transaction_id, out_trade_no, sub_order_no, sub_order_id)):
            raise ValueError(
                "Provide a payment identifier: transaction_id, out_trade_no, sub_order_no, sub_order_id"
            )
        return await self._call(
            "/cgi-bin/mch/customs/customdeclarequery",
            fields(
                customs=customs,
                transaction_id=transaction_id,
                out_trade_no=out_trade_no,
                sub_order_no=sub_order_no,
                sub_order_id=sub_order_id,
                **options,
            ),
            asynchronous=True,
            request_model=CustomDeclareQueryRequest,
            default_processor=response_parser(CustomDeclareQueryResponse),
        )
