# Generated from src/pay/api/bill.py by tools/generate_aio_api.py.
"""微信支付账单接口."""

from typing import Optional

from ...core.request import parse_query, validate_request
from ...core.responses import response_parser
from .._resource import PayResource
from ..models.bill import (
    GetFundFlowBillParams,
    GetFundFlowBillResponse,
    GetTradeBillParams,
    GetTradeBillResponse,
)


class BillAPI(PayResource):
    """微信支付账单接口."""

    @validate_request
    async def get_trade_bill(
        self,
        *,
        bill_date: str,
        bill_type: Optional[str] = None,
        tar_type: Optional[str] = None,
    ) -> GetTradeBillResponse:
        """接口英文名：GET /v3/bill/tradebill.

        该接口用于申请交易账单。

        Args:
            bill_date (str): 账单日期。
            bill_type (Optional[str]): 账单类型。
            tar_type (Optional[str]): 压缩类型。

        Returns:
            GetTradeBillResponse: 包含 hash_type、hash_value、download_url。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4013071227.md
        """
        return await self._arequest(
            "GET",
            "/v3/bill/tradebill",
            params=parse_query(
                GetTradeBillParams,
                {
                    "bill_date": bill_date,
                    "bill_type": bill_type,
                    "tar_type": tar_type,
                },
            ),
            result_processor=self._with_download_urls(
                response_parser(GetTradeBillResponse), "download_url"
            ),
        )

    @validate_request
    async def get_fund_flow_bill(
        self,
        *,
        bill_date: str,
        account_type: Optional[str] = None,
        tar_type: Optional[str] = None,
    ) -> GetFundFlowBillResponse:
        """接口英文名：GET /v3/bill/fundflowbill.

        该接口用于申请资金账单。

        Args:
            bill_date (str): 账单日期。
            account_type (Optional[str]): 资金账户类型。
            tar_type (Optional[str]): 压缩类型。

        Returns:
            GetFundFlowBillResponse: 包含 hash_type、hash_value、download_url。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4013071235.md
        """
        return await self._arequest(
            "GET",
            "/v3/bill/fundflowbill",
            params=parse_query(
                GetFundFlowBillParams,
                {
                    "bill_date": bill_date,
                    "account_type": account_type,
                    "tar_type": tar_type,
                },
            ),
            result_processor=self._with_download_urls(
                response_parser(GetFundFlowBillResponse), "download_url"
            ),
        )

    @validate_request
    async def download(
        self, *, download_url: str, hash_type: str, hash_value: str
    ) -> bytes:
        """接口英文名：GET {download_url}.

        该接口用于下载账单。

        Args:
            download_url (str): 微信返回的文件下载地址。
            hash_type (str): 申请下载时返回的摘要算法。
            hash_value (str): 申请下载时返回的文件摘要。

        Returns:
            bytes: 下载文件的原始字节。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4013071238.md
        """
        return await self.client._download(
            self._download_url(download_url),
            hash_type,
            hash_value,
            asynchronous=True,
            bill=True,
        )
