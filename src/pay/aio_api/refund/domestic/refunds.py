# Generated from src/pay/api/refund/domestic/refunds.py by tools/generate_aio_api.py.
from typing import Optional

from .....core.request import renamed_keywords, validate_request
from .....core.responses import response_parser
from ...._resource import JSON, PayResource, segment
from ....models.refund.domestic.refunds import (
    ApplyAbnormalRefundRequest,
    ApplyAbnormalRefundResponse,
    CreateRefundRequest,
    CreateRefundResponse,
    GetRefundResponse,
)


class RefundsAPI(PayResource):
    @validate_request
    async def create_refund(
        self,
        *,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
        out_refund_no: str,
        reason: Optional[str] = None,
        notify_url: Optional[str] = None,
        funds_account: Optional[str] = None,
        amount: JSON,
        goods_detail: Optional[list] = None,
    ) -> CreateRefundResponse:
        """接口英文名：POST /v3/refund/domestic/refunds

        该接口用于申请退款。

        :param transaction_id: 微信支付订单号，与 out_trade_no 二选一。
        :type transaction_id: Optional[str]
        :param out_trade_no: 商户订单号，与 transaction_id 二选一。
        :type out_trade_no: Optional[str]
        :param out_refund_no: 商户退款单号。
        :type out_refund_no: str
        :param reason: 退款原因，最多 80 字节。订单金额不超过 1 元且为部分退款时，用户的退款通知中不展示原因。
        :type reason: Optional[str]
        :param notify_url: 退款结果回调url。
        :type notify_url: Optional[str]
        :param funds_account: 退款资金来源。
        :type funds_account: Optional[str]
        :param amount: 退款金额对象。refund、total 和 currency 必填。人民币金额以分为单位，currency 填 "CNY"。

            - refund（int，退款金额）
            - from（可选对象列表，每项的 account 指定出资账户，amount 为该账户承担的退款金额）
            - total（int，原订单金额）
            - currency（str，退款币种）

        :type amount: JSON
        :param goods_detail: 退款商品。
            每个元素使用以下字段。

            - merchant_goods_id（str，商户侧商品编码）
            - wechatpay_goods_id（str，微信侧商品编码）
            - goods_name（str，商品名称）
            - unit_price（int，商品单价）
            - refund_amount（int，商品退款金额）
            - refund_quantity（int，商品退货数量）

        :type goods_detail: Optional[list]
        :returns: CreateRefundResponse 对象，包含 refund_id、out_refund_no、transaction_id、out_trade_no 等字段。
        :rtype: CreateRefundResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4013071036.md
        """
        return await self._arequest(
            "POST",
            "/v3/refund/domestic/refunds",
            json=CreateRefundRequest(
                transaction_id=transaction_id,
                out_trade_no=out_trade_no,
                out_refund_no=out_refund_no,
                reason=reason,
                notify_url=notify_url,
                funds_account=funds_account,
                amount=amount,
                goods_detail=goods_detail,
            ).to_payload(),
            result_processor=response_parser(CreateRefundResponse),
        )

    @validate_request
    async def get_refund(self, *, out_refund_no: str) -> GetRefundResponse:
        """接口英文名：GET /v3/refund/domestic/refunds/{out_refund_no}

        该接口用于查询单笔退款（通过商户退款单号）。

        :param out_refund_no: 商户退款单号。
        :type out_refund_no: str
        :returns: GetRefundResponse 对象，包含 refund_id、out_refund_no、transaction_id、out_trade_no 等字段。
        :rtype: GetRefundResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4013071041.md
        """
        return await self._arequest(
            "GET",
            f"/v3/refund/domestic/refunds/{segment(out_refund_no)}",
            result_processor=response_parser(GetRefundResponse),
        )

    @renamed_keywords(type="refund_method")
    @validate_request
    async def apply_abnormal_refund(
        self,
        *,
        refund_id: str,
        out_refund_no: str,
        refund_method: str,
        bank_type: Optional[str] = None,
        bank_account: Optional[str] = None,
        real_name: Optional[str] = None,
    ) -> ApplyAbnormalRefundResponse:
        """接口英文名：POST /v3/refund/domestic/refunds/{refund_id}/apply-abnormal-refund

        该接口用于发起异常退款。

        :param refund_id: 微信支付退款单号。
        :type refund_id: str
        :param out_refund_no: 商户退款单号。
        :type out_refund_no: str
        :param refund_method: 异常退款处理方式。
        :type refund_method: str
        :param bank_type: 开户银行。
        :type bank_type: Optional[str]
        :param bank_account: 收款银行卡号。传入明文，由 Client 加密后发送。
        :type bank_account: Optional[str]
        :param real_name: 收款用户姓名。传入明文，由 Client 加密后发送。
        :type real_name: Optional[str]
        :returns: ApplyAbnormalRefundResponse 对象，包含 refund_id、out_refund_no、transaction_id、out_trade_no 等字段。
        :rtype: ApplyAbnormalRefundResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4013071193.md
        """
        return await self.client._sensitive_request(
            "POST",
            self._url(
                f"/v3/refund/domestic/refunds/{segment(refund_id)}/apply-abnormal-refund"
            ),
            ApplyAbnormalRefundRequest(
                out_refund_no=out_refund_no,
                type=refund_method,
                bank_type=bank_type,
                bank_account=bank_account,
                real_name=real_name,
            ).to_payload(),
            ("bank_account", "real_name"),
            asynchronous=True,
            result_processor=response_parser(ApplyAbnormalRefundResponse),
        )
