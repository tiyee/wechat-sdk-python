# Generated from src/pay/api/profit_sharing/bills.py by tools/generate_aio_api.py.
"""微信支付分账账单接口."""

from typing import Optional

from ....core.request import parse_query, validate_request
from ....core.responses import response_parser
from ..._resource import PayResource
from ...models.profit_sharing.bills import (
    GetBillParams,
    GetBillResponse,
)


class BillsAPI(PayResource):
    """微信支付分账账单接口."""

    @validate_request
    async def get_bill(
        self, *, bill_date: str, tar_type: Optional[str] = None
    ) -> GetBillResponse:
        """接口英文名：GET /v3/profitsharing/bills.

        该接口用于申请分账账单。

        Args:
            bill_date (str): 账单日期。
            tar_type (Optional[str]): 压缩类型。

        Returns:
            GetBillResponse: 包含 hash_type、hash_value、download_url。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012529628.md
        """
        return await self._arequest(
            "GET",
            "/v3/profitsharing/bills",
            params=parse_query(
                GetBillParams, {"bill_date": bill_date, "tar_type": tar_type}
            ),
            result_processor=self._with_download_urls(
                response_parser(GetBillResponse), "download_url"
            ),
        )
