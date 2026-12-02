# Generated from src/miniapp/api/virtual_payment/settlement.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.models.virtual_payment.settlement import (
    BindTransferAccountRequest,
    CreateWithdrawOrderRequest,
    CreateWithdrawOrderResponse,
    QueryBizBalanceRequest,
    QueryBizBalanceResponse,
    QueryTransferAccountRequest,
    QueryTransferAccountResponse,
    QueryWithdrawOrderRequest,
    QueryWithdrawOrderResponse,
)
from wechat_sdk.miniapp.models.virtual_payment.signatures import PaymentSignatureParams

from ._base import VirtualPaymentGroupAPI


class SettlementAPI(VirtualPaymentGroupAPI):
    @validate_request
    async def bind_transfer_account(
        self,
        *,
        transfer_account_uid: Optional[int] = None,
        transfer_account_org_name: Optional[str] = None,
        env: Optional[int] = None,
    ) -> StatusResponse:
        """接口英文名：bind_transfer_accout

        该接口用于绑定广告金充值账户。

        :param transfer_account_uid: 充值账户 uid。
        :type transfer_account_uid: Optional[int]
        :param transfer_account_org_name: 充值账户主体名称。
        :type transfer_account_org_name: Optional[str]
        :param env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        :type env: Optional[int]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_bind_transfer_accout.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_bind_transfer_accout.md
        """
        return await self._arequest(
            "POST",
            "/xpay/bind_transfer_accout",
            json=BindTransferAccountRequest(
                transfer_account_uid=transfer_account_uid,
                transfer_account_org_name=transfer_account_org_name,
                env=env,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def create_withdraw_order(
        self,
        withdraw_no: str,
        env: int,
        *,
        withdraw_amount: Optional[str] = None,
        pay_sig: Optional[str] = None,
    ) -> CreateWithdrawOrderResponse:
        """接口英文名：create_withdraw_order

        该接口用于创建提现单。

        :param withdraw_no: 提现单单号，长度为[8,32]，字符只允许使用字母、数字、'_'、'-'。
        :type withdraw_no: str
        :param env: 0-正式环境 1-沙箱环境。
        :type env: int
        :param withdraw_amount: 提现的金额，单位元，例如提现1分钱请使用0.01，允许不传，不传的情况下表示全额提现。
        :type withdraw_amount: Optional[str]
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: CreateWithdrawOrderResponse 对象，包含 withdraw_no、wx_withdraw_no。
        :rtype: CreateWithdrawOrderResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_create_withdraw_order.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_create_withdraw_order.md
        """
        return await self._xpay(
            "/xpay/create_withdraw_order",
            CreateWithdrawOrderRequest(
                withdraw_no=withdraw_no, withdraw_amount=withdraw_amount, env=env
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(CreateWithdrawOrderResponse),
        )

    @validate_request
    async def query_biz_balance(
        self,
        env: int,
        *,
        pay_sig: Optional[str] = None,
    ) -> QueryBizBalanceResponse:
        """接口英文名：query_biz_balance

        该接口用于查询商家账户可提现余额。

        :param env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        :type env: int
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: QueryBizBalanceResponse 对象中的 balance_available 表示可提现余额。
        :rtype: QueryBizBalanceResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_biz_balance.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_biz_balance.md
        """
        return await self._xpay(
            "/xpay/query_biz_balance",
            QueryBizBalanceRequest(env=env).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(QueryBizBalanceResponse),
        )

    @validate_request
    async def query_transfer_account(self, env: int) -> QueryTransferAccountResponse:
        """接口英文名：query_transfer_account

        该接口用于查询广告金充值账户。

        :param env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        :type env: int
        :returns: QueryTransferAccountResponse 对象中的 acct_list 表示广告金充值账户列表。
        :rtype: QueryTransferAccountResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_transfer_account.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_transfer_account.md
        """
        return await self._arequest(
            "POST",
            "/xpay/query_transfer_account",
            json=QueryTransferAccountRequest(env=env).to_payload(),
            result_processor=response_parser(QueryTransferAccountResponse),
        )

    @validate_request
    async def query_withdraw_order(
        self,
        withdraw_no: str,
        env: int,
        *,
        pay_sig: Optional[str] = None,
    ) -> QueryWithdrawOrderResponse:
        """接口英文名：query_withdraw_order

        该接口用于查询提现单。

        :param withdraw_no: 提现单单号。
        :type withdraw_no: str
        :param env: 0-正式环境 1-沙箱环境。
        :type env: int
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: QueryWithdrawOrderResponse 对象，包含 withdraw_no、status、withdraw_amount、wx_withdraw_no 等字段。
        :rtype: QueryWithdrawOrderResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_withdraw_order.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_withdraw_order.md
        """
        return await self._xpay(
            "/xpay/query_withdraw_order",
            QueryWithdrawOrderRequest(withdraw_no=withdraw_no, env=env).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(QueryWithdrawOrderResponse),
        )

    bind_transfer_accout = bind_transfer_account
