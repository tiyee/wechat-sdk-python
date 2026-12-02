# Generated from src/miniapp/api/virtual_payment/orders.py by tools/generate_aio_api.py.
from typing import Any, Optional

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.request import parse_query, renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.models.virtual_payment.orders import (
    CancelCurrencyPayRequest,
    CancelCurrencyPayResponse,
    CurrencyPayRequest,
    CurrencyPayResponse,
    NotifyProvideGoodsRequest,
    PresentCurrencyRequest,
    PresentCurrencyResponse,
    QueryOrderIdByIosOrderRequest,
    QueryOrderIdByIosOrderResponse,
    QueryOrderRequest,
    QueryOrderResponse,
    QueryUserBalanceRequest,
    QueryUserBalanceResponse,
    RefundOrderRequest,
    RefundOrderResponse,
)
from wechat_sdk.miniapp.models.virtual_payment.signatures import (
    PaymentSignatureParams,
    UserPaymentSignatureParams,
)

from ._base import VirtualPaymentGroupAPI


class OrdersAPI(VirtualPaymentGroupAPI):
    @renamed_keywords(openid="open_id")
    @validate_request
    async def cancel_currency_pay(
        self,
        open_id: str,
        env: int,
        user_ip: str,
        pay_order_id: str,
        order_id: str,
        amount: int,
        *,
        signature: Optional[str] = None,
        pay_sig: Optional[str] = None,
        session_key: Optional[str] = None,
    ) -> CancelCurrencyPayResponse:
        """接口英文名：cancel_currency_pay

        该接口用于代币支付退款。

        :param open_id: 用户的openid。
        :type open_id: str
        :param env: 0-正式环境 1-沙箱环境。
        :type env: int
        :param user_ip: 用户ip，例如1.1.1.1。
        :type user_ip: str
        :param pay_order_id: 代币支付(调用currency_pay接口时)时传的order_id。
        :type pay_order_id: str
        :param order_id: 本次退款单的单号。
        :type order_id: str
        :param amount: 退款金额。
        :type amount: int
        :param signature: 用户态签名。
        :type signature: Optional[str]
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :param session_key: 当前用户会话密钥。
        :type session_key: Optional[str]
        :returns: CancelCurrencyPayResponse 对象中的 order_id 表示退款订单号。
        :rtype: CancelCurrencyPayResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_cancel_currency_pay.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_cancel_currency_pay.md
        """
        return await self._xpay(
            "/xpay/cancel_currency_pay",
            CancelCurrencyPayRequest(
                openid=open_id,
                env=env,
                user_ip=user_ip,
                pay_order_id=pay_order_id,
                order_id=order_id,
                amount=amount,
            ).to_payload(),
            parse_query(
                UserPaymentSignatureParams, {"signature": signature, "pay_sig": pay_sig}
            ),
            session_key=session_key,
            user_signature=True,
            result_processor=response_parser(CancelCurrencyPayResponse),
        )

    @renamed_keywords(openid="open_id", payitem="pay_item")
    @validate_request
    async def currency_pay(
        self,
        *,
        signature: Optional[str] = None,
        pay_sig: Optional[str] = None,
        open_id: Optional[str] = None,
        env: Optional[int] = None,
        user_ip: Optional[str] = None,
        amount: Optional[int] = None,
        order_id: Optional[str] = None,
        pay_item: Optional[str] = None,
        remark: Optional[str] = None,
        session_key: Optional[str] = None,
    ) -> CurrencyPayResponse:
        """接口英文名：currency_pay

        该接口用于扣减代币。

        :param signature: 用户态签名。
        :type signature: Optional[str]
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :param open_id: 用户的openid。
        :type open_id: Optional[str]
        :param env: 0-正式环境 1-沙箱环境。
        :type env: Optional[int]
        :param user_ip: 用户ip，例如:1.1.1.1。
        :type user_ip: Optional[str]
        :param amount: 支付的代币数量。
        :type amount: Optional[int]
        :param order_id: 订单号。
        :type order_id: Optional[str]
        :param pay_item: 物品信息。
        :type pay_item: Optional[str]
        :param remark: 备注。
        :type remark: Optional[str]
        :param session_key: 当前用户会话密钥。
        :type session_key: Optional[str]
        :returns: CurrencyPayResponse 对象，包含 order_id、balance、used_present_amount。
        :rtype: CurrencyPayResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_currency_pay.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_currency_pay.md
        """
        return await self._xpay(
            "/xpay/currency_pay",
            CurrencyPayRequest(
                openid=open_id,
                env=env,
                user_ip=user_ip,
                amount=amount,
                order_id=order_id,
                payitem=pay_item,
                remark=remark,
            ).to_payload(),
            parse_query(
                UserPaymentSignatureParams, {"signature": signature, "pay_sig": pay_sig}
            ),
            session_key=session_key,
            user_signature=True,
            result_processor=response_parser(CurrencyPayResponse),
        )

    @validate_request
    async def notify_provide_goods(
        self,
        env: int,
        *,
        order_id: Optional[str] = None,
        wx_order_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：notify_provide_goods

        该接口用于通知已发货完成。

        :param env: 0-正式环境 1-沙箱环境。
        :type env: int
        :param order_id: 下单时传的单号。
        :type order_id: Optional[str]
        :param wx_order_id: 微信内部单号(与order_id二选一)。
        :type wx_order_id: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_notify_provide_goods.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_notify_provide_goods.md
        """
        return await self._arequest(
            "POST",
            "/xpay/notify_provide_goods",
            json=NotifyProvideGoodsRequest(
                order_id=order_id, wx_order_id=wx_order_id, env=env
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def present_currency(
        self,
        open_id: str,
        env: int,
        order_id: str,
        amount: int,
        *,
        pay_sig: Optional[str] = None,
    ) -> PresentCurrencyResponse:
        """接口英文名：present_currency

        该接口用于代币赠送。

        :param open_id: 用户的openid。
        :type open_id: str
        :param env: 0-正式环境 1-沙箱环境。
        :type env: int
        :param order_id: 赠送单号。
        :type order_id: str
        :param amount: 赠送金额。
        :type amount: int
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: PresentCurrencyResponse 对象，包含 balance、order_id、present_balance。
        :rtype: PresentCurrencyResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_present_currency.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_present_currency.md
        """
        return await self._xpay(
            "/xpay/present_currency",
            PresentCurrencyRequest(
                openid=open_id, env=env, order_id=order_id, amount=amount
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(PresentCurrencyResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def query_order(
        self,
        open_id: str,
        env: int,
        *,
        pay_sig: Optional[str] = None,
        order_id: Optional[str] = None,
        wx_order_id: Optional[str] = None,
    ) -> QueryOrderResponse:
        """接口英文名：query_order

        该接口用于查询创建的订单。

        :param open_id: 用户的openid。
        :type open_id: str
        :param env: 0-正式环境 1-沙箱环境。
        :type env: int
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :param order_id: 创建的订单号。
        :type order_id: Optional[str]
        :param wx_order_id: 微信内部单号(与order_id二选一)。
        :type wx_order_id: Optional[str]
        :returns: QueryOrderResponse 对象中的 order 表示订单信息。
        :rtype: QueryOrderResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_order.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_order.md
        """
        return await self._xpay(
            "/xpay/query_order",
            QueryOrderRequest(
                openid=open_id, env=env, order_id=order_id, wx_order_id=wx_order_id
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(QueryOrderResponse),
        )

    @validate_request
    async def query_order_id_by_ios_order(
        self,
        ios_order_id: Any,
        *,
        pay_sig: Optional[str] = None,
    ) -> QueryOrderIdByIosOrderResponse:
        """接口英文名：query_order_id_by_ios_order

        该接口用于查询苹果订单对应单号。

        :param ios_order_id: ios 订单侧订单号。
        :type ios_order_id: Any
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: QueryOrderIdByIosOrderResponse 对象中的 order_info_list 表示查询到的订单列表，可能为空数组。
        :rtype: QueryOrderIdByIosOrderResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_order_id_by_ios_order.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_order_id_by_ios_order.md
        """
        return await self._xpay(
            "/xpay/query_order_id_by_ios_order",
            QueryOrderIdByIosOrderRequest(ios_order_id=ios_order_id).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(QueryOrderIdByIosOrderResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def query_user_balance(
        self,
        open_id: str,
        env: int,
        user_ip: str,
        *,
        signature: Optional[str] = None,
        pay_sig: Optional[str] = None,
        session_key: Optional[str] = None,
    ) -> QueryUserBalanceResponse:
        """接口英文名：query_user_balance

        该接口用于查询代币余额。

        :param open_id: 用户的openid。
        :type open_id: str
        :param env: 0-正式环境 1-沙箱环境。
        :type env: int
        :param user_ip: 用户ip，例如:1.1.1.1。
        :type user_ip: str
        :param signature: 用户态签名。
        :type signature: Optional[str]
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :param session_key: 当前用户会话密钥。
        :type session_key: Optional[str]
        :returns: QueryUserBalanceResponse 对象，包含 balance、present_balance、sum_save、sum_present 等字段。
        :rtype: QueryUserBalanceResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_user_balance.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_user_balance.md
        """
        return await self._xpay(
            "/xpay/query_user_balance",
            QueryUserBalanceRequest(
                openid=open_id, env=env, user_ip=user_ip
            ).to_payload(),
            parse_query(
                UserPaymentSignatureParams, {"signature": signature, "pay_sig": pay_sig}
            ),
            session_key=session_key,
            user_signature=True,
            result_processor=response_parser(QueryUserBalanceResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def refund_order(
        self,
        open_id: str,
        refund_order_id: str,
        left_fee: int,
        refund_fee: int,
        biz_meta: str,
        refund_reason: str,
        req_from: str,
        env: int,
        *,
        pay_sig: Optional[str] = None,
        order_id: Optional[str] = None,
        wx_order_id: Optional[str] = None,
    ) -> RefundOrderResponse:
        """接口英文名：refund_order

        该接口用于启动订单退款任务。

        :param open_id: 下单时的用户openid。
        :type open_id: str
        :param refund_order_id: 本次退款时需要传的单号，长度为[8,32]，字符只允许使用字母、数字、'_'、'-'。
        :type refund_order_id: str
        :param left_fee: 当前单剩余可退金额，单位分，可以通过调用query_order接口查到。
        :type left_fee: int
        :param refund_fee: 本次退款金额（分），必须大于 0 且不超过 left_fee。
        :type refund_fee: int
        :param biz_meta: 商家自定义数据，传入后可在query_order接口查询时原样返回，长度需要[0,1024]。
        :type biz_meta: str
        :param refund_reason: 退款原因：0 暂无描述，1 产品问题，2 售后问题，3 用户意愿，4 价格问题，5 其他。
        :type refund_reason: str
        :param req_from: 退款来源，当前仅支持以下值 1-人工客服退款，即用户电话给客服，由客服发起退款流程 2-用户自己发起退款流程 3-其它。
        :type req_from: str
        :param env: 0-正式环境 1-沙箱环境。
        :type env: int
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :param order_id: 下单时的单号，即jsapi接口传入的OutTradeNo，与wx_order_id字段二选一。
        :type order_id: Optional[str]
        :param wx_order_id: 支付单对应的微信侧单号，与order_id字段二选一。
        :type wx_order_id: Optional[str]
        :returns: RefundOrderResponse 对象，包含 refund_order_id、refund_wx_order_id、pay_order_id、pay_wx_order_id。
        :rtype: RefundOrderResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_refund_order.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_refund_order.md
        """
        return await self._xpay(
            "/xpay/refund_order",
            RefundOrderRequest(
                openid=open_id,
                order_id=order_id,
                wx_order_id=wx_order_id,
                refund_order_id=refund_order_id,
                left_fee=left_fee,
                refund_fee=refund_fee,
                biz_meta=biz_meta,
                refund_reason=refund_reason,
                req_from=req_from,
                env=env,
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(RefundOrderResponse),
        )
