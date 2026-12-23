# Generated from src/pay/v2/api/micro_pay.py by tools/generate_aio_api.py.
"""微信支付 V2 付款码支付接口."""

from typing import Any, Callable, Union, overload

import httpx

from ....core.request import renamed_keywords, validate_request
from ....core.responses import response_parser
from ..._resource import fields
from .._resource import DecodedT, ResultT, V2Resource
from ..models.micro_pay import PayRequest, PayResponse


class MicroPayAPI(V2Resource):
    """微信支付 V2 付款码支付接口."""

    @overload
    async def pay(
        self,
        *,
        out_trade_no: str,
        body: str,
        total_fee: Union[int, str],
        sp_bill_create_ip: str,
        auth_code: str,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: Callable[[DecodedT], ResultT],
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def pay(
        self,
        *,
        out_trade_no: str,
        body: str,
        total_fee: Union[int, str],
        sp_bill_create_ip: str,
        auth_code: str,
        result_processor: Callable[[dict[str, Any]], ResultT],
        response_decoder: None = None,
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def pay(
        self,
        *,
        out_trade_no: str,
        body: str,
        total_fee: Union[int, str],
        sp_bill_create_ip: str,
        auth_code: str,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: None = None,
        **options: Any,
    ) -> DecodedT: ...
    @overload
    async def pay(
        self,
        *,
        out_trade_no: str,
        body: str,
        total_fee: Union[int, str],
        sp_bill_create_ip: str,
        auth_code: str,
        response_decoder: None = None,
        result_processor: None = None,
        **options: Any,
    ) -> PayResponse: ...

    @renamed_keywords(spbill_create_ip="sp_bill_create_ip")
    @validate_request
    async def pay(
        self,
        *,
        out_trade_no: str,
        body: str,
        total_fee: Union[int, str],
        sp_bill_create_ip: str,
        auth_code: str,
        **options: Any,
    ) -> Union[PayResponse, ResultT, DecodedT]:
        """接口英文名：POST /pay/micropay.

        该接口用于付款码支付。

        Args:
            out_trade_no (str): 商户订单号。
            body (str): 商品描述。
            total_fee (Union[int, str]): 订单金额。
            sp_bill_create_ip (str): 终端IP。
            auth_code (str): 付款码。
            **options (Any): 其他业务字段。response_decoder 可自定义解码，result_processor 接收解码结果。

        Returns:
            Union[PayResponse, ResultT, DecodedT]: 默认返回 PayResponse 对象，包含 device_info、open_id、is_subscribe、trade_type 等字段。自定义处理时返回最后一个回调的结果。

        Notes:
            https://pay.weixin.qq.com/doc/v2/merchant/4011937125.md
        """
        return await self._call(
            "/pay/micropay",
            fields(
                out_trade_no=out_trade_no,
                body=body,
                total_fee=total_fee,
                spbill_create_ip=sp_bill_create_ip,
                auth_code=auth_code,
                **options,
            ),
            asynchronous=True,
            request_model=PayRequest,
            default_processor=response_parser(PayResponse),
        )
