# Generated from src/pay/api/profit_sharing/bills.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import PayResource
from wechat_sdk.pay.models.profit_sharing.bills import GetBillParams, GetBillResponse


class BillsAPI(PayResource):
    @validate_request
    async def get_bill(
        self, *, bill_date: str, tar_type: Optional[str] = None
    ) -> GetBillResponse:
        """接口英文名：GET /v3/profitsharing/bills

        该接口用于申请分账账单。

        :param bill_date: 账单日期。
        :type bill_date: str
        :param tar_type: 压缩类型。
        :type tar_type: Optional[str]
        :returns: GetBillResponse 对象，包含 hash_type、hash_value、download_url。
        :rtype: GetBillResponse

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
