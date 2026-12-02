# Generated from src/pay/api/partner/transactions/order.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import PayResource, one_id, segment
from wechat_sdk.pay.models.partner.transactions.order import (
    EmptyResponse,
    PartnerMerchants,
    PartnerOrderResponse,
)


class OrderAPI(PayResource):
    @renamed_keywords(sub_mchid="sub_mch_id")
    @validate_request
    async def get_order(
        self,
        *,
        sub_mch_id: str,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
    ) -> PartnerOrderResponse:
        """接口英文名：GET /v3/pay/partner/transactions/id/{transaction_id}

        该接口用于按微信支付订单号或商户订单号查询子商户支付订单。

        :param transaction_id: 微信支付订单号。
        :type transaction_id: Optional[str]
        :param out_trade_no: 商户订单号，与 transaction_id 二选一。
        :type out_trade_no: Optional[str]
        :param sub_mch_id: 本次收款的子商户号。
        :type sub_mch_id: str
        :returns: PartnerOrderResponse 对象。订单的 trade_state 和商户订单号。付款人信息在 payer 中，amount 内的金额以分为单位。
        :rtype: PartnerOrderResponse
        :raises ValueError: 未指定订单号、同时指定两种订单号或传入空标识。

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
        """接口英文名：POST /v3/pay/partner/transactions/out-trade-no/{out_trade_no}/close

        该接口用于按商户订单号关闭尚未支付的子商户支付订单。

        :param out_trade_no: 商户订单号。
        :type out_trade_no: str
        :param sub_mch_id: 本次收款的子商户号。
        :type sub_mch_id: str
        :returns: EmptyResponse 对象。微信支付成功响应没有包体。
        :rtype: EmptyResponse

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
