# Generated from src/pay/v2/api/micro_pay.py by tools/generate_aio_api.py.
from typing import Any, Callable, Union, overload

import httpx

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import fields
from wechat_sdk.pay.v2._resource import DecodedT, ResultT, V2Resource
from wechat_sdk.pay.v2.models.micro_pay import PayResponse


class MicroPayAPI(V2Resource):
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
        """接口英文名：POST /pay/micropay

        该接口用于付款码支付。

        :param out_trade_no: 商户订单号。
        :type out_trade_no: str
        :param body: 商品描述。
        :type body: str
        :param total_fee: 订单金额。
        :type total_fee: Union[int, str]
        :param sp_bill_create_ip: 终端IP。
        :type sp_bill_create_ip: str
        :param auth_code: 付款码。
        :type auth_code: str
        :param options: 其他业务字段。response_decoder 可自定义解码，result_processor 接收解码结果。
        :type options: Any
        :returns: 默认返回 PayResponse 对象，包含 device_info、open_id、is_subscribe、trade_type 等字段。自定义处理时返回最后一个回调的结果。
        :rtype: Union[PayResponse, ResultT, DecodedT]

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
            default_processor=response_parser(PayResponse),
        )
