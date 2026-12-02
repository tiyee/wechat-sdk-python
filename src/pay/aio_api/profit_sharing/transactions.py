# Generated from src/pay/api/profit_sharing/transactions.py by tools/generate_aio_api.py.
from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import PayResource, segment
from wechat_sdk.pay.models.profit_sharing.transactions import GetAmountsResponse


class TransactionsAPI(PayResource):
    @validate_request
    async def get_amounts(self, *, transaction_id: str) -> GetAmountsResponse:
        """接口英文名：GET /v3/profitsharing/transactions/{transaction_id}/amounts

        该接口用于查询剩余待分金额。

        :param transaction_id: 微信订单号。
        :type transaction_id: str
        :returns: GetAmountsResponse 对象，包含 transaction_id、unsplit_amount。
        :rtype: GetAmountsResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012457939.md
        """
        return await self._arequest(
            "GET",
            f"/v3/profitsharing/transactions/{segment(transaction_id)}/amounts",
            result_processor=response_parser(GetAmountsResponse),
        )
