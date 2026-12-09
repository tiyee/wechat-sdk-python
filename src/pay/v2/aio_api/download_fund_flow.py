# Generated from src/pay/v2/api/download_fund_flow.py by tools/generate_aio_api.py.
from typing import Any, Callable, Union, overload

import httpx

from ....core.request import validate_request
from ..._resource import fields
from .._resource import DecodedT, ResultT, V2Resource
from ..models.download_fund_flow import DownloadRequest


class DownloadFundFlowAPI(V2Resource):
    @overload
    async def download(
        self,
        *,
        bill_date: str,
        account_type: str,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: Callable[[DecodedT], ResultT],
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def download(
        self,
        *,
        bill_date: str,
        account_type: str,
        result_processor: Callable[[bytes], ResultT],
        response_decoder: None = None,
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def download(
        self,
        *,
        bill_date: str,
        account_type: str,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: None = None,
        **options: Any,
    ) -> DecodedT: ...
    @overload
    async def download(
        self,
        *,
        bill_date: str,
        account_type: str,
        response_decoder: None = None,
        result_processor: None = None,
        **options: Any,
    ) -> bytes: ...

    @validate_request
    async def download(
        self, *, bill_date: str, account_type: str, **options: Any
    ) -> Union[bytes, ResultT, DecodedT]:
        """接口英文名：POST /pay/downloadfundflow

        该接口用于下载资金账单。

        :param bill_date: 资金账单日期。
        :type bill_date: str
        :param account_type: 资金账户类型。
        :type account_type: str
        :param options: 其他业务字段。response_decoder 可自定义解码，result_processor 接收解码结果。
        :type options: Any
        :returns: 默认返回账单文件的原始字节。自定义处理时返回最后一个回调的结果。
        :rtype: Union[bytes, ResultT, DecodedT]

        https://pay.weixin.qq.com/doc/v2/merchant/4011939779.md
        """
        return await self._call(
            "/pay/downloadfundflow",
            fields(bill_date=bill_date, account_type=account_type, **options),
            asynchronous=True,
            request_model=DownloadRequest,
            response_decoder=self.client.response_decoder.bill,
        )
