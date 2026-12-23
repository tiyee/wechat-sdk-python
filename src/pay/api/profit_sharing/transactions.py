"""微信支付分账支付交易接口."""

from ....core.request import validate_request
from ....core.responses import response_parser
from ..._resource import PayResource, segment
from ...models.profit_sharing.transactions import GetAmountsResponse


class TransactionsAPI(PayResource):
    """微信支付分账支付交易接口."""

    @validate_request
    def get_amounts(self, *, transaction_id: str) -> GetAmountsResponse:
        """接口英文名：GET /v3/profitsharing/transactions/{transaction_id}/amounts.

        该接口用于查询剩余待分金额。

        Args:
            transaction_id (str): 微信订单号。

        Returns:
            GetAmountsResponse: 包含 transaction_id、unsplit_amount。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012457939.md
        """
        return self._request(
            "GET",
            f"/v3/profitsharing/transactions/{segment(transaction_id)}/amounts",
            result_processor=response_parser(GetAmountsResponse),
        )
