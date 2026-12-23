# Generated from src/pay/api/med_ins/refunds.py by tools/generate_aio_api.py.
"""微信支付医保支付退款接口."""

from ....core.request import parse_query, validate_request
from ....core.responses import response_parser
from ..._resource import PayResource
from ...models.med_ins.refunds import (
    EmptyResponse,
    NotifyRefundBody,
    NotifyRefundParams,
)


class RefundsAPI(PayResource):
    """微信支付医保支付退款接口."""

    @validate_request
    async def notify(
        self,
        *,
        mix_trade_no: str,
        med_refund_total_fee: int,
        med_refund_gov_fee: int,
        med_refund_self_fee: int,
        med_refund_other_fee: int,
        refund_time: str,
        out_refund_no: str,
    ) -> EmptyResponse:
        """接口英文名：POST /v3/med-ins/refunds/notify.

        该接口用于向微信医保上报混合订单的医保退款结果。

        Args:
            mix_trade_no (str): 医保自费混合订单号。
            med_refund_total_fee (int): 医保退款的总金额，单位为分。
            med_refund_gov_fee (int): 医保统筹退款金额，单位为分。
            med_refund_self_fee (int): 医保个账退款金额，单位为分。
            med_refund_other_fee (int): 医保其他退款金额，单位为分。
            refund_time (str): 医保退款成功时间。
            out_refund_no (str): 医疗机构退款单号。

        Returns:
            EmptyResponse: 微信支付成功响应没有包体。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4016781561.md
        """
        return await self._arequest(
            "POST",
            "/v3/med-ins/refunds/notify",
            params=parse_query(NotifyRefundParams, {"mix_trade_no": mix_trade_no}),
            json=NotifyRefundBody(
                med_refund_total_fee=med_refund_total_fee,
                med_refund_gov_fee=med_refund_gov_fee,
                med_refund_self_fee=med_refund_self_fee,
                med_refund_other_fee=med_refund_other_fee,
                refund_time=refund_time,
                out_refund_no=out_refund_no,
            ).to_payload(),
            result_processor=response_parser(EmptyResponse),
        )
