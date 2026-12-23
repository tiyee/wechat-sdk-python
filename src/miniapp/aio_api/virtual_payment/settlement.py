# Generated from src/miniapp/api/virtual_payment/settlement.py by tools/generate_aio_api.py.
"""小程序虚拟支付结算接口."""

from typing import Optional

from ....core.models import StatusResponse
from ....core.request import parse_query, validate_request
from ....core.responses import response_parser
from ...models.virtual_payment.settlement import (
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
from ...models.virtual_payment.signatures import (
    PaymentSignatureParams,
)
from ._base import VirtualPaymentGroupAPI


class SettlementAPI(VirtualPaymentGroupAPI):
    """小程序虚拟支付结算接口."""

    @validate_request
    async def bind_transfer_account(
        self,
        *,
        transfer_account_uid: Optional[int] = None,
        transfer_account_org_name: Optional[str] = None,
        env: Optional[int] = None,
    ) -> StatusResponse:
        """接口英文名：bind_transfer_accout.

        该接口用于绑定广告金充值账户。

        Args:
            transfer_account_uid (Optional[int]): 充值账户 uid。
            transfer_account_org_name (Optional[str]): 充值账户主体名称。
            env (Optional[int]): 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：create_withdraw_order.

        该接口用于创建提现单。

        Args:
            withdraw_no (str): 提现单单号，长度为[8,32]，字符只允许使用字母、数字、'_'、'-'。
            env (int): 0-正式环境 1-沙箱环境。
            withdraw_amount (Optional[str]): 提现的金额，单位元，例如提现1分钱请使用0.01，允许不传，不传的情况下表示全额提现。
            pay_sig (Optional[str]): 支付签名。

        Returns:
            CreateWithdrawOrderResponse: 包含 withdraw_no、wx_withdraw_no。

        Notes:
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
        """接口英文名：query_biz_balance.

        该接口用于查询商家账户可提现余额。

        Args:
            env (int): 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
            pay_sig (Optional[str]): 支付签名。

        Returns:
            QueryBizBalanceResponse: balance_available 表示可提现余额。

        Notes:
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
        """接口英文名：query_transfer_account.

        该接口用于查询广告金充值账户。

        Args:
            env (int): 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。

        Returns:
            QueryTransferAccountResponse: acct_list 表示广告金充值账户列表。

        Notes:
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
        """接口英文名：query_withdraw_order.

        该接口用于查询提现单。

        Args:
            withdraw_no (str): 提现单单号。
            env (int): 0-正式环境 1-沙箱环境。
            pay_sig (Optional[str]): 支付签名。

        Returns:
            QueryWithdrawOrderResponse: 包含 withdraw_no、status、withdraw_amount、wx_withdraw_no 等字段。

        Notes:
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
