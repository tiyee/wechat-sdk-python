# Generated from src/pay/v2/api/pay_itil.py by tools/generate_aio_api.py.
from typing import Any, Callable, Union, overload

import httpx

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import fields
from wechat_sdk.pay.v2._resource import DecodedT, ResultT, V2Resource
from wechat_sdk.pay.v2.models.pay_itil import ReportResponse


class PayItilAPI(V2Resource):
    @overload
    async def report(
        self,
        *,
        interface_url: str,
        user_ip: str,
        trades: Union[str, list],
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: Callable[[DecodedT], ResultT],
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def report(
        self,
        *,
        interface_url: str,
        user_ip: str,
        trades: Union[str, list],
        result_processor: Callable[[dict[str, Any]], ResultT],
        response_decoder: None = None,
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def report(
        self,
        *,
        interface_url: str,
        user_ip: str,
        trades: Union[str, list],
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: None = None,
        **options: Any,
    ) -> DecodedT: ...
    @overload
    async def report(
        self,
        *,
        interface_url: str,
        user_ip: str,
        trades: Union[str, list],
        response_decoder: None = None,
        result_processor: None = None,
        **options: Any,
    ) -> ReportResponse: ...

    @validate_request
    async def report(
        self,
        *,
        interface_url: str,
        user_ip: str,
        trades: Union[str, list],
        **options: Any,
    ) -> Union[ReportResponse, ResultT, DecodedT]:
        """接口英文名：POST /payitil/report

        该接口用于交易保障上报。

        :param interface_url: 接口URL。
        :type interface_url: str
        :param user_ip: 访问接口IP。
        :type user_ip: str
        :param trades: 上报数据包。
        :type trades: Union[str, list]
        :param options: 其他业务字段。response_decoder 可自定义解码，result_processor 接收解码结果。
        :type options: Any
        :returns: 默认返回记录上报状态的 ReportResponse 对象。自定义处理时返回最后一个回调的结果。
        :rtype: Union[ReportResponse, ResultT, DecodedT]

        https://pay.weixin.qq.com/doc/v2/merchant/4011939966.md
        """
        return await self._call(
            "/payitil/report",
            fields(
                interface_url=interface_url, user_ip=user_ip, trades=trades, **options
            ),
            asynchronous=True,
            default_processor=response_parser(ReportResponse),
        )
