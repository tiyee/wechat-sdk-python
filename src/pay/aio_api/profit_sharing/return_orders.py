# Generated from src/pay/api/profit_sharing/return_orders.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import parse_query, renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import PayResource, segment
from wechat_sdk.pay.models.profit_sharing.return_orders import (
    CreateReturnOrderRequest,
    CreateReturnOrderResponse,
    GetReturnOrderParams,
    GetReturnOrderResponse,
)


class ReturnOrdersAPI(PayResource):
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
        """接口英文名：POST /v3/profitsharing/return-orders

        该接口用于请求分账回退。

        :param order_id: 微信分账单号，与 out_order_no 二选一。
        :type order_id: Optional[str]
        :param out_order_no: 商户分账单号，与 order_id 二选一。
        :type out_order_no: Optional[str]
        :param out_return_no: 商户回退单号。
        :type out_return_no: str
        :param return_mch_id: 回退商户号。
        :type return_mch_id: str
        :param amount: 回退金额，单位为分。
        :type amount: int
        :param description: 回退描述。
        :type description: str
        :returns: CreateReturnOrderResponse 对象，包含 order_id、out_order_no、out_return_no、return_id 等字段。
        :rtype: CreateReturnOrderResponse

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
        """接口英文名：GET /v3/profitsharing/return-orders/{out_return_no}

        该接口用于查询分账回退结果。

        :param out_return_no: 商户回退单号。
        :type out_return_no: str
        :param out_order_no: 商户分账单号。
        :type out_order_no: str
        :returns: GetReturnOrderResponse 对象，包含 order_id、out_order_no、out_return_no、return_id 等字段。
        :rtype: GetReturnOrderResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012526279.md
        """
        return await self._arequest(
            "GET",
            f"/v3/profitsharing/return-orders/{segment(out_return_no)}",
            params=parse_query(GetReturnOrderParams, {"out_order_no": out_order_no}),
            result_processor=response_parser(GetReturnOrderResponse),
        )
