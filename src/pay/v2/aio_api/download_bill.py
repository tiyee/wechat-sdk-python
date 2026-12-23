# Generated from src/pay/v2/api/download_bill.py by tools/generate_aio_api.py.
"""微信支付 V2 交易账单下载接口."""

from typing import Any, Callable, Union, overload

import httpx

from ....core.request import validate_request
from ..._resource import fields
from .._resource import DecodedT, ResultT, V2Resource
from ..models.download_bill import DownloadRequest


class DownloadBillAPI(V2Resource):
    """微信支付 V2 交易账单下载接口."""

    @overload
    async def download(
        self,
        *,
        bill_date: str,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: Callable[[DecodedT], ResultT],
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def download(
        self,
        *,
        bill_date: str,
        result_processor: Callable[[bytes], ResultT],
        response_decoder: None = None,
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def download(
        self,
        *,
        bill_date: str,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: None = None,
        **options: Any,
    ) -> DecodedT: ...
    @overload
    async def download(
        self,
        *,
        bill_date: str,
        response_decoder: None = None,
        result_processor: None = None,
        **options: Any,
    ) -> bytes: ...

    @validate_request
    async def download(
        self, *, bill_date: str, **options: Any
    ) -> Union[bytes, ResultT, DecodedT]:
        """接口英文名：POST /pay/downloadbill.

        该接口用于下载交易账单。

        Args:
            bill_date (str): 对账单日期。
            **options (Any): 其他业务字段。response_decoder 可自定义解码，result_processor 接收解码结果。

        Returns:
            Union[bytes, ResultT, DecodedT]: 默认返回账单文件的原始字节。自定义处理时返回最后一个回调的结果。

        Notes:
            https://pay.weixin.qq.com/doc/v2/merchant/4011939627.md
        """
        return await self._call(
            "/pay/downloadbill",
            fields(bill_date=bill_date, **options),
            asynchronous=True,
            request_model=DownloadRequest,
            response_decoder=self.client.response_decoder.bill,
        )
