# Generated from src/miniapp/api/virtual_payment/subscriptions.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.request import parse_query, renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.models.virtual_payment.signatures import PaymentSignatureParams
from wechat_sdk.miniapp.models.virtual_payment.subscriptions import (
    CancelSubscribeContractRequest,
    QuerySubscribeContractRequest,
    QuerySubscribeContractResponse,
    SendSubscribePrePaymentRequest,
    SubmitSubscribePayOrderRequest,
)

from ._base import VirtualPaymentGroupAPI


class SubscriptionsAPI(VirtualPaymentGroupAPI):
    @renamed_keywords(openid="open_id")
    @validate_request
    async def cancel_subscribe_contract(
        self,
        open_id: str,
        termination_reason: str,
        product_id: str,
        out_contract_code: str,
        *,
        pay_sig: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：cancel_subscribe_contract

        该接口用于商家解约。

        :param open_id: 用户的openid。
        :type open_id: str
        :param termination_reason: 解约原因。
        :type termination_reason: str
        :param product_id: 道具 id，需为订阅制道具。
        :type product_id: str
        :param out_contract_code: 签约时传入的协议号。
        :type out_contract_code: str
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_cancel_subscribe_contract.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_cancel_subscribe_contract.md
        """
        return await self._xpay(
            "/xpay/cancel_subscribe_contract",
            CancelSubscribeContractRequest(
                openid=open_id,
                termination_reason=termination_reason,
                product_id=product_id,
                out_contract_code=out_contract_code,
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def query_subscribe_contract(
        self,
        open_id: str,
        product_id: str,
        out_contract_code: str,
        *,
        pay_sig: Optional[str] = None,
    ) -> QuerySubscribeContractResponse:
        """接口英文名：query_subscribe_contract

        该接口用于查询签约关系。

        :param open_id: 用户的openid。
        :type open_id: str
        :param product_id: 道具 id，需为订阅制道具。
        :type product_id: str
        :param out_contract_code: 签约时传入的协议号。
        :type out_contract_code: str
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: QuerySubscribeContractResponse 对象中的 authorization_state 表示SIGNED: 签约生效中。
        :rtype: QuerySubscribeContractResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_subscribe_contract.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_subscribe_contract.md
        """
        return await self._xpay(
            "/xpay/query_subscribe_contract",
            QuerySubscribeContractRequest(
                openid=open_id,
                product_id=product_id,
                out_contract_code=out_contract_code,
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(QuerySubscribeContractResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def send_subscribe_pre_payment(
        self,
        open_id: str,
        deduct_price: int,
        product_id: str,
        out_contract_code: str,
        *,
        pay_sig: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：send_subscribe_pre_payment

        该接口用于预通知扣款。

        :param open_id: 用户的openid。
        :type open_id: str
        :param deduct_price: 金额/分，属于 [100，道具价格]。
        :type deduct_price: int
        :param product_id: 道具 id，需为订阅制道具。
        :type product_id: str
        :param out_contract_code: 签约时传入的协议号。
        :type out_contract_code: str
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_send_subscribe_pre_payment.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_send_subscribe_pre_payment.md
        """
        return await self._xpay(
            "/xpay/send_subscribe_pre_payment",
            SendSubscribePrePaymentRequest(
                openid=open_id,
                deduct_price=deduct_price,
                product_id=product_id,
                out_contract_code=out_contract_code,
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def submit_subscribe_pay_order(
        self,
        open_id: str,
        offer_id: str,
        buy_quantity: int,
        currency_type: str,
        product_id: str,
        deduct_price: int,
        order_id: str,
        attach: str,
        *,
        pay_sig: Optional[str] = None,
        env: Optional[int] = None,
    ) -> StatusResponse:
        """接口英文名：submit_subscribe_pay_order

        该接口用于发起订阅扣款。

        :param open_id: 用户的openid。
        :type open_id: str
        :param offer_id: 在米大师侧申请的应用 id, mp-支付基础配置中的offerid。
        :type offer_id: str
        :param buy_quantity: 购买数量，填：1。
        :type buy_quantity: int
        :param currency_type: 币种，填：CNY。
        :type currency_type: str
        :param product_id: 订阅道具ID。
        :type product_id: str
        :param deduct_price: 扣款金额(分), 属于 [1，道具价格]。
        :type deduct_price: int
        :param order_id: 业务订单号。
        :type order_id: str
        :param attach: 透传数据, 发货通知时会透传给开发者。
        :type attach: str
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :param env: 环境配置, 0 正式环境, 仅支持正式环境。
        :type env: Optional[int]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_submit_subscribe_pay_order.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_submit_subscribe_pay_order.md
        """
        return await self._xpay(
            "/xpay/submit_subscribe_pay_order",
            SubmitSubscribePayOrderRequest(
                openid=open_id,
                offer_id=offer_id,
                buy_quantity=buy_quantity,
                env=env,
                currency_type=currency_type,
                product_id=product_id,
                deduct_price=deduct_price,
                order_id=order_id,
                attach=attach,
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(StatusResponse),
        )
