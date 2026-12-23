# Generated from src/miniapp/api/virtual_payment/orders.py by tools/generate_aio_api.py.
"""小程序虚拟支付订单接口."""

from typing import Optional

from ....core.models import StatusResponse
from ....core.request import (
    parse_query,
    renamed_keywords,
    validate_request,
)
from ....core.responses import response_parser
from ...models.virtual_payment.orders import (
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
from ...models.virtual_payment.signatures import (
    PaymentSignatureParams,
    UserPaymentSignatureParams,
)
from ._base import VirtualPaymentGroupAPI


class OrdersAPI(VirtualPaymentGroupAPI):
    """小程序虚拟支付订单接口."""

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
        """接口英文名：cancel_currency_pay.

        该接口用于代币支付退款。

        Args:
            open_id (str): 用户的openid。
            env (int): 0-正式环境 1-沙箱环境。
            user_ip (str): 用户ip，例如1.1.1.1。
            pay_order_id (str): 代币支付(调用currency_pay接口时)时传的order_id。
            order_id (str): 本次退款单的单号。
            amount (int): 退款金额。
            signature (Optional[str]): 用户态签名。
            pay_sig (Optional[str]): 支付签名。
            session_key (Optional[str]): 当前用户会话密钥。

        Returns:
            CancelCurrencyPayResponse: order_id 表示退款订单号。

        Notes:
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
        """接口英文名：currency_pay.

        该接口用于扣减代币。

        Args:
            signature (Optional[str]): 用户态签名。
            pay_sig (Optional[str]): 支付签名。
            open_id (Optional[str]): 用户的openid。
            env (Optional[int]): 0-正式环境 1-沙箱环境。
            user_ip (Optional[str]): 用户ip，例如:1.1.1.1。
            amount (Optional[int]): 支付的代币数量。
            order_id (Optional[str]): 订单号。
            pay_item (Optional[str]): 物品信息。
            remark (Optional[str]): 备注。
            session_key (Optional[str]): 当前用户会话密钥。

        Returns:
            CurrencyPayResponse: 包含 order_id、balance、used_present_amount。

        Notes:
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
        """接口英文名：notify_provide_goods.

        该接口用于通知已发货完成。

        Args:
            env (int): 0-正式环境 1-沙箱环境。
            order_id (Optional[str]): 下单时传的单号。
            wx_order_id (Optional[str]): 微信内部单号(与order_id二选一)。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：present_currency.

        该接口用于代币赠送。

        Args:
            open_id (str): 用户的openid。
            env (int): 0-正式环境 1-沙箱环境。
            order_id (str): 赠送单号。
            amount (int): 赠送金额。
            pay_sig (Optional[str]): 支付签名。

        Returns:
            PresentCurrencyResponse: 包含 balance、order_id、present_balance。

        Notes:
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
        """接口英文名：query_order.

        该接口用于查询创建的订单。

        Args:
            open_id (str): 用户的openid。
            env (int): 0-正式环境 1-沙箱环境。
            pay_sig (Optional[str]): 支付签名。
            order_id (Optional[str]): 创建的订单号。
            wx_order_id (Optional[str]): 微信内部单号(与order_id二选一)。

        Returns:
            QueryOrderResponse: order 表示订单信息。

        Notes:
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
        ios_order_id: str,
        *,
        pay_sig: Optional[str] = None,
    ) -> QueryOrderIdByIosOrderResponse:
        """接口英文名：query_order_id_by_ios_order.

        该接口用于查询苹果订单对应单号。

        Args:
            ios_order_id (str): ios 订单侧订单号。
            pay_sig (Optional[str]): 支付签名。

        Returns:
            QueryOrderIdByIosOrderResponse: order_info_list 表示查询到的订单列表，可能为空数组。

        Notes:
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
        """接口英文名：query_user_balance.

        该接口用于查询代币余额。

        Args:
            open_id (str): 用户的openid。
            env (int): 0-正式环境 1-沙箱环境。
            user_ip (str): 用户ip，例如:1.1.1.1。
            signature (Optional[str]): 用户态签名。
            pay_sig (Optional[str]): 支付签名。
            session_key (Optional[str]): 当前用户会话密钥。

        Returns:
            QueryUserBalanceResponse: 包含 balance、present_balance、sum_save、sum_present 等字段。

        Notes:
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
        """接口英文名：refund_order.

        该接口用于启动订单退款任务。

        Args:
            open_id (str): 下单时的用户openid。
            refund_order_id (str): 本次退款时需要传的单号，长度为[8,32]，字符只允许使用字母、数字、'_'、'-'。
            left_fee (int): 当前单剩余可退金额，单位分，可以通过调用query_order接口查到。
            refund_fee (int): 本次退款金额（分），必须大于 0 且不超过 left_fee。
            biz_meta (str): 商家自定义数据，传入后可在query_order接口查询时原样返回，长度需要[0,1024]。
            refund_reason (str): 退款原因：0 暂无描述，1 产品问题，2 售后问题，3 用户意愿，4 价格问题，5 其他。
            req_from (str): 退款来源，当前仅支持以下值 1-人工客服退款，即用户电话给客服，由客服发起退款流程 2-用户自己发起退款流程 3-其它。
            env (int): 0-正式环境 1-沙箱环境。
            pay_sig (Optional[str]): 支付签名。
            order_id (Optional[str]): 下单时的单号，即jsapi接口传入的OutTradeNo，与wx_order_id字段二选一。
            wx_order_id (Optional[str]): 支付单对应的微信侧单号，与order_id字段二选一。

        Returns:
            RefundOrderResponse: 包含 refund_order_id、refund_wx_order_id、pay_order_id、pay_wx_order_id。

        Notes:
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
