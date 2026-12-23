# Generated from src/pay/api/partner/transactions/order.py by tools/generate_aio_api.py.
"""微信支付服务商订单接口."""

from typing import Optional

from .....core.request import renamed_keywords, validate_request
from .....core.responses import response_parser
from ...._resource import PayResource, one_id, segment
from ....models.partner.transactions.order import (
    EmptyResponse,
    PartnerMerchants,
    PartnerOrderResponse,
)


class OrderAPI(PayResource):
    """微信支付服务商订单接口."""

    @renamed_keywords(sub_mchid="sub_mch_id")
    @validate_request
    async def get_order(
        self,
        *,
        sub_mch_id: str,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
    ) -> PartnerOrderResponse:
        """接口英文名：GET /v3/pay/partner/transactions/id/{transaction_id}.

        该接口用于按微信支付订单号或商户订单号查询子商户支付订单。

        Args:
            sub_mch_id (str): 本次收款的子商户号。
            transaction_id (Optional[str]): 微信支付订单号。
            out_trade_no (Optional[str]): 商户订单号，与 transaction_id 二选一。

        Returns:
            PartnerOrderResponse: 订单的 trade_state 和商户订单号。付款人信息在 payer 中，amount 内的金额以分为单位。

        Raises:
            ValueError: 未指定订单号、同时指定两种订单号或传入空标识。

        Notes:
            https://pay.wechatpay.cn/doc/v3/partner/4012738964
            传入 out_trade_no 时使用 GET /v3/pay/partner/transactions/out-trade-no/{out_trade_no}。
            https://pay.wechatpay.cn/doc/v3/partner/4012739008
        """
        selected = one_id(transaction_id=transaction_id, out_trade_no=out_trade_no)
        if "transaction_id" in selected:
            path = f"/v3/pay/partner/transactions/id/{segment(transaction_id)}"
        else:
            path = f"/v3/pay/partner/transactions/out-trade-no/{segment(out_trade_no)}"
        return await self._arequest(
            "GET",
            path,
            params=PartnerMerchants(
                sp_mchid=self.client.merchant.mchid, sub_mchid=sub_mch_id
            ).to_payload(),
            result_processor=response_parser(PartnerOrderResponse),
        )

    @renamed_keywords(sub_mchid="sub_mch_id")
    @validate_request
    async def close_order(
        self,
        *,
        sub_mch_id: str,
        out_trade_no: str,
    ) -> EmptyResponse:
        """接口英文名：POST /v3/pay/partner/transactions/out-trade-no/{out_trade_no}/close.

        该接口用于按商户订单号关闭尚未支付的子商户支付订单。

        Args:
            sub_mch_id (str): 本次收款的子商户号。
            out_trade_no (str): 商户订单号。

        Returns:
            EmptyResponse: 微信支付成功响应没有包体。

        Notes:
            https://pay.wechatpay.cn/doc/v3/partner/4012760108
        """
        return await self._arequest(
            "POST",
            f"/v3/pay/partner/transactions/out-trade-no/{segment(out_trade_no)}/close",
            json=PartnerMerchants(
                sp_mchid=self.client.merchant.mchid, sub_mchid=sub_mch_id
            ).to_payload(),
            result_processor=response_parser(EmptyResponse),
        )
