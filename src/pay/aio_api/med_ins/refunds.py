# Generated from src/pay/api/med_ins/refunds.py by tools/generate_aio_api.py.
from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import PayResource
from wechat_sdk.pay.models.med_ins.refunds import (
    EmptyResponse,
    NotifyRefundBody,
    NotifyRefundParams,
)


class RefundsAPI(PayResource):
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
        """接口英文名：POST /v3/med-ins/refunds/notify

        该接口用于向微信医保上报混合订单的医保退款结果。

        :param mix_trade_no: 医保自费混合订单号。
        :type mix_trade_no: str
        :param med_refund_total_fee: 医保退款的总金额，单位为分。
        :type med_refund_total_fee: int
        :param med_refund_gov_fee: 医保统筹退款金额，单位为分。
        :type med_refund_gov_fee: int
        :param med_refund_self_fee: 医保个账退款金额，单位为分。
        :type med_refund_self_fee: int
        :param med_refund_other_fee: 医保其他退款金额，单位为分。
        :type med_refund_other_fee: int
        :param refund_time: 医保退款成功时间。
        :type refund_time: str
        :param out_refund_no: 医疗机构退款单号。
        :type out_refund_no: str
        :returns: EmptyResponse 对象。微信支付成功响应没有包体。
        :rtype: EmptyResponse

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
