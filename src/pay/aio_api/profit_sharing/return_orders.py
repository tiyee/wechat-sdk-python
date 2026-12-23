# Generated from src/pay/api/profit_sharing/return_orders.py by tools/generate_aio_api.py.
"""微信支付分账回退接口."""

from typing import Optional

from ....core.request import (
    parse_query,
    renamed_keywords,
    validate_request,
)
from ....core.responses import response_parser
from ..._resource import PayResource, segment
from ...models.profit_sharing.return_orders import (
    CreateReturnOrderRequest,
    CreateReturnOrderResponse,
    GetReturnOrderParams,
    GetReturnOrderResponse,
)


class ReturnOrdersAPI(PayResource):
    """微信支付分账回退接口."""

    @renamed_keywords(return_mchid="return_mch_id")
    @validate_request
    async def create_return_order(
        self,
        *,
        order_id: Optional[str] = None,
        out_order_no: Optional[str] = None,
        out_return_no: str,
        return_mch_id: str,
        amount: int,
        description: str,
    ) -> CreateReturnOrderResponse:
        """接口英文名：POST /v3/profitsharing/return-orders.

        该接口用于请求分账回退。

        Args:
            order_id (Optional[str]): 微信分账单号，与 out_order_no 二选一。
            out_order_no (Optional[str]): 商户分账单号，与 order_id 二选一。
            out_return_no (str): 商户回退单号。
            return_mch_id (str): 回退商户号。
            amount (int): 回退金额，单位为分。
            description (str): 回退描述。

        Returns:
            CreateReturnOrderResponse: 包含 order_id、out_order_no、out_return_no、return_id 等字段。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012525287.md
        """
        return await self._arequest(
            "POST",
            "/v3/profitsharing/return-orders",
            json=CreateReturnOrderRequest(
                order_id=order_id,
                out_order_no=out_order_no,
                out_return_no=out_return_no,
                return_mchid=return_mch_id,
                amount=amount,
                description=description,
            ).to_payload(),
            result_processor=response_parser(CreateReturnOrderResponse),
        )

    @validate_request
    async def get_return_order(
        self, *, out_return_no: str, out_order_no: str
    ) -> GetReturnOrderResponse:
        """接口英文名：GET /v3/profitsharing/return-orders/{out_return_no}.

        该接口用于查询分账回退结果。

        Args:
            out_return_no (str): 商户回退单号。
            out_order_no (str): 商户分账单号。

        Returns:
            GetReturnOrderResponse: 包含 order_id、out_order_no、out_return_no、return_id 等字段。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012526279.md
        """
        return await self._arequest(
            "GET",
            f"/v3/profitsharing/return-orders/{segment(out_return_no)}",
            params=parse_query(GetReturnOrderParams, {"out_order_no": out_order_no}),
            result_processor=response_parser(GetReturnOrderResponse),
        )
