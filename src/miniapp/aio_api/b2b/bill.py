# Generated from src/miniapp/api/b2b/bill.py by tools/generate_aio_api.py.
"""小程序 B2B 支付账单接口."""

from typing import Optional

from ....core.request import JSON, renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.b2b.bill import (
    AddProfitSharingAccountRequest,
    CloseB2BOrderRequest,
    CreateProfitSharingOrderRequest,
    CreateWqfLinkRequest,
    CreateWqfLinkResponse,
    DelProfitSharingAccountRequest,
    DownloadBillRequest,
    DownloadBillResponse,
    FinishProfitSharingOrderRequest,
    GetAppKeyRequest,
    GetAppKeyResponse,
    GetMchBalanceRequest,
    GetMchBalanceResponse,
    GetMchInfoResponse,
    GetOrderRequest,
    GetOrderResponse,
    GetRefundRequest,
    GetRefundResponse,
    GetWqfChargeFeeRequest,
    GetWqfChargeFeeResponse,
    ManualWithdrawRequest,
    QueryProfitSharingAccountRequest,
    QueryProfitSharingAccountResponse,
    QueryProfitSharingOrderRequest,
    QueryProfitSharingOrderResponse,
    QueryProfitSharingRemainAmtRequest,
    QueryProfitSharingRemainAmtResponse,
    QueryRefundProfitSharingOrderRequest,
    QueryRefundProfitSharingOrderResponse,
    QueryWithdrawRequest,
    QueryWithdrawResponse,
    RefundOrderRequest,
    RefundOrderResponse,
    RefundProfitSharingRequest,
    RegisterOnlyWqfRequest,
    RetailGetMchOrderRequest,
    RetailGetMchOrderResponse,
    RetailRegisterMchRequest,
    RetailRegisterMchResponse,
    RetailUploadMchFileRequest,
    RetailUploadMchFileResponse,
    SetAutoWithdrawRequest,
    SetMchProfitRateRequest,
    StatusResponse,
    UpdateWqfChargeFeeRequest,
    UpdateWqfChargeFeeResponse,
)
from .._base import MiniAppAPI, _legacy_positionals


class BillAPI(MiniAppAPI):
    """小程序 B2B 支付账单接口.

    Attributes:
        DOWNLOAD_HOSTS: 允许下载的主机名。
    """

    DOWNLOAD_HOSTS = (
        "api.weixin.qq.com",
        "api.mch.weixin.qq.com",
        "api2.mch.weixin.qq.com",
    )

    @_legacy_positionals("payee_id")
    @validate_request
    async def add_profit_sharing_account(
        self,
        pay_sig: Optional[str] = None,
        *,
        profit_sharing_relation_type: str,
        payee_type: str,
        payee_id: str,
        payee_name: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：addProfitSharingAccount.

        该接口用于添加分账方。

        Args:
            pay_sig (Optional[str]): 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
            profit_sharing_relation_type (str): 分账接收方关系类型。
            payee_type (str): 分账接收方类型。
            payee_id (str): 分账接收方标识。
            payee_name (Optional[str]): 分账接收方名称（分账接收方为商户号时必填）。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_addprofitsharingaccount.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_addprofitsharingaccount.md
        """
        return await self.client._b2b_request(
            type(self),
            "/retail/B2b/addprofitsharingaccount",
            asynchronous=True,
            pay_sig=pay_sig,
            payload=AddProfitSharingAccountRequest(
                profit_sharing_relation_type=profit_sharing_relation_type,
                payee_type=payee_type,
                payee_id=payee_id,
                payee_name=payee_name,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def close_b2b_order(
        self,
        pay_sig: Optional[str] = None,
        *,
        out_trade_no: Optional[str] = None,
        order_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：closeB2bOrder.

        该接口用于关闭订单。

        Args:
            pay_sig (Optional[str]): 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
            out_trade_no (Optional[str]): 商户订单号。
            order_id (Optional[str]): B2b支付订单号。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_closeb2border.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_closeb2border.md
        """
        return await self.client._b2b_request(
            type(self),
            "/retail/B2b/closeb2border",
            asynchronous=True,
            pay_sig=pay_sig,
            payload=CloseB2BOrderRequest(
                mchid=self.client._require_credential("mch_id"),
                out_trade_no=out_trade_no,
                order_id=order_id,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(mchid="mch_id")
    @_legacy_positionals("receiver_account")
    @validate_request
    async def create_profit_sharing_order(
        self,
        pay_sig: Optional[str] = None,
        *,
        mch_id: str,
        out_trade_no: str,
        profit_fee: int,
        receiver_type: str,
        receiver_account: str,
    ) -> StatusResponse:
        """接口英文名：createProfitSharingOrder.

        该接口用于请求分账。

        Args:
            pay_sig (Optional[str]): 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
            mch_id (str): 子商户id。
            out_trade_no (str): 支付单 id。
            profit_fee (int): 分账费用。
            receiver_type (str): 分账接收方类型。
            receiver_account (str): 分账接收方账号。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_createprofitsharingorder.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_createprofitsharingorder.md
        """
        return await self.client._b2b_request(
            type(self),
            "/retail/B2b/createprofitsharingorder",
            asynchronous=True,
            pay_sig=pay_sig,
            payload=CreateProfitSharingOrderRequest(
                mchid=mch_id,
                out_trade_no=out_trade_no,
                profit_fee=profit_fee,
                receiver_type=receiver_type,
                receiver_account=receiver_account,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def create_wqf_link(self, request_no: str) -> CreateWqfLinkResponse:
        """接口英文名：createWqfLink.

        该接口用于跳转银行转账页面。

        Args:
            request_no (str): 银行转账开通单号。

        Returns:
            CreateWqfLinkResponse: 包含 url、expire_time。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_createwqflink.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_createwqflink.md
        """
        return await self._arequest(
            "POST",
            "/retail/B2b/createwqflink",
            json=CreateWqfLinkRequest(request_no=request_no).to_payload(),
            result_processor=response_parser(CreateWqfLinkResponse),
        )

    @_legacy_positionals("payee_id")
    @validate_request
    async def del_profit_sharing_account(
        self, pay_sig: Optional[str] = None, *, payee_type: str, payee_id: str
    ) -> StatusResponse:
        """接口英文名：delProfitSharingAccount.

        该接口用于删除分账方。

        Args:
            pay_sig (Optional[str]): 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
            payee_type (str): 分账接收方类型。
            payee_id (str): 分账接收方标识。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_delprofitsharingaccount.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_delprofitsharingaccount.md
        """
        return await self.client._b2b_request(
            type(self),
            "/retail/B2b/delprofitsharingaccount",
            asynchronous=True,
            pay_sig=pay_sig,
            payload=DelProfitSharingAccountRequest(
                payee_type=payee_type, payee_id=payee_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @_legacy_positionals("bill_date")
    @validate_request
    async def download_bill(
        self, pay_sig: Optional[str] = None, *, bill_date: str
    ) -> DownloadBillResponse:
        """接口英文名：downLoadBill.

        该接口用于下载交易账单与资金账单。

        Args:
            pay_sig (Optional[str]): 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
            bill_date (str): 账单日期，格式:yyyymmdd。

        Returns:
            DownloadBillResponse: 包含 success_bill_url、refund_bill_url、all_bill_url、fund_bill_url 等字段。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_downloadbill.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_downloadbill.md
        """
        return await self.client._b2b_request(
            type(self),
            "/retail/B2b/downloadbill",
            asynchronous=True,
            pay_sig=pay_sig,
            payload=DownloadBillRequest(
                mchid=self.client.mch_id or "", bill_date=bill_date
            ).to_payload(),
            result_processor=self._with_download_urls(
                response_parser(DownloadBillResponse),
                "success_bill_url",
                "refund_bill_url",
                "all_bill_url",
                "fund_bill_url",
                "profit_sharing_bill_url",
                "profit_refund_bill_url",
                "bank_pay_fund_bill_url",
            ),
        )

    @renamed_keywords(mchid="mch_id")
    @_legacy_positionals("out_trade_no")
    @validate_request
    async def finish_profit_sharing_order(
        self, pay_sig: Optional[str] = None, *, mch_id: str, out_trade_no: str
    ) -> StatusResponse:
        """接口英文名：finishProfitSharingOrder.

        该接口用于完成分账。

        Args:
            pay_sig (Optional[str]): 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
            mch_id (str): 子商户id。
            out_trade_no (str): 订单 id。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_finishprofitsharingorder.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_finishprofitsharingorder.md
        """
        return await self.client._b2b_request(
            type(self),
            "/retail/B2b/finishprofitsharingorder",
            asynchronous=True,
            pay_sig=pay_sig,
            payload=FinishProfitSharingOrderRequest(
                mchid=mch_id, out_trade_no=out_trade_no
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_app_key(self) -> GetAppKeyResponse:
        """接口英文名：getAppKey.

        该接口用于获取密钥AppKey。

        Returns:
            GetAppKeyResponse: 包含 app_key、sandbox_app_key。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_getappkey.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_getappkey.md
        """
        return await self._arequest(
            "POST",
            "/retail/B2b/getappkey",
            json=GetAppKeyRequest(
                mchid=self.client._require_credential("mch_id")
            ).to_payload(),
            result_processor=response_parser(GetAppKeyResponse),
        )

    @validate_request
    async def get_mch_balance(
        self, pay_sig: Optional[str] = None
    ) -> GetMchBalanceResponse:
        """接口英文名：getMchBalance.

        该接口用于查询账户余额。

        Args:
            pay_sig (Optional[str]): 支付签名，省略时由 Client 使用 B2B 商户密钥计算。

        Returns:
            GetMchBalanceResponse: balance_list 表示账户资金。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_getmchbalance.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_getmchbalance.md
        """
        return await self.client._b2b_request(
            type(self),
            "/retail/B2b/getmchbalance",
            asynchronous=True,
            pay_sig=pay_sig,
            payload=GetMchBalanceRequest(
                mchid=self.client._require_credential("mch_id")
            ).to_payload(),
            result_processor=response_parser(GetMchBalanceResponse),
        )

    @validate_request
    async def get_mch_info(self) -> GetMchInfoResponse:
        """接口英文名：getMchInfo.

        该接口用于获取小程序下所有商户的信息。

        Returns:
            GetMchInfoResponse: 包含 mch_list、total。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_getmchinfo.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_getmchinfo.md
        """
        return await self._arequest(
            "POST",
            "/retail/B2b/getmchinfo",
            result_processor=response_parser(GetMchInfoResponse),
        )

    @validate_request
    async def get_order(
        self,
        pay_sig: Optional[str] = None,
        *,
        out_trade_no: Optional[str] = None,
        order_id: Optional[str] = None,
    ) -> GetOrderResponse:
        """接口英文名：getOrder.

        该接口用于按微信 B2B 订单号或商户订单号查询指定订单。

        Args:
            pay_sig (Optional[str]): 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
            out_trade_no (Optional[str]): 商户订单号（6 至 32 个字符），与 order_id 二选一。
            order_id (Optional[str]): B2B 支付订单号（1 至 32 个字符），与 out_trade_no 二选一。

        Returns:
            GetOrderResponse: 包含 mch_id、out_trade_no、order_id、pay_status 等字段。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_getorder.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_getorder.md
        """
        return await self.client._b2b_request(
            type(self),
            "/retail/B2b/getorder",
            asynchronous=True,
            pay_sig=pay_sig,
            payload=GetOrderRequest(
                mchid=self.client._require_credential("mch_id"),
                out_trade_no=out_trade_no,
                order_id=order_id,
            ).to_payload(),
            result_processor=response_parser(GetOrderResponse),
        )

    @_legacy_positionals("out_refund_no")
    @validate_request
    async def get_refund(
        self,
        pay_sig: Optional[str] = None,
        *,
        out_refund_no: str,
        refund_id: Optional[str] = None,
    ) -> GetRefundResponse:
        """接口英文名：getRefund.

        该接口用于查询退款。

        Args:
            pay_sig (Optional[str]): 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
            out_refund_no (str): 商户退款单号。
            refund_id (Optional[str]): B2b支付退款单号。

        Returns:
            GetRefundResponse: 包含 refund_id、out_refund_no、order_id、out_trade_no 等字段。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_getrefund.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_getrefund.md
        """
        return await self.client._b2b_request(
            type(self),
            "/retail/B2b/getrefund",
            asynchronous=True,
            pay_sig=pay_sig,
            payload=GetRefundRequest(
                mchid=self.client._require_credential("mch_id"),
                out_refund_no=out_refund_no,
                refund_id=refund_id,
            ).to_payload(),
            result_processor=response_parser(GetRefundResponse),
        )

    @renamed_keywords(sub_mchid="sub_mch_id")
    @validate_request
    async def get_wqf_charge_fee(self, sub_mch_id: str) -> GetWqfChargeFeeResponse:
        """接口英文名：getWqfChargeFee.

        该接口用于查询银行转账的技术服务费率。

        Args:
            sub_mch_id (str): 商户号。

        Returns:
            GetWqfChargeFeeResponse: 包含 merchant_name、certified_charge_fee_numerator、uncertified_charge_fee_numerator。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_getwqfchargefee.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_getwqfchargefee.md
        """
        return await self._arequest(
            "POST",
            "/retail/B2b/getwqfchargefee",
            json=GetWqfChargeFeeRequest(sub_mchid=sub_mch_id).to_payload(),
            result_processor=response_parser(GetWqfChargeFeeResponse),
        )

    @_legacy_positionals("out_withdraw_no")
    @validate_request
    async def manual_withdraw(
        self,
        pay_sig: Optional[str] = None,
        *,
        withdraw_amount: int,
        out_withdraw_no: str,
    ) -> StatusResponse:
        """接口英文名：manualWithdraw.

        该接口用于发起手动提现。

        Args:
            pay_sig (Optional[str]): 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
            withdraw_amount (int): 提现金额，单位为分，金额需大于0。
            out_withdraw_no (str): 外部提现单号。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_manualwithdraw.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_manualwithdraw.md
        """
        return await self.client._b2b_request(
            type(self),
            "/retail/B2b/withdraw",
            asynchronous=True,
            pay_sig=pay_sig,
            payload=ManualWithdrawRequest(
                mchid=self.client._require_credential("mch_id"),
                withdraw_amount=withdraw_amount,
                out_withdraw_no=out_withdraw_no,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def query_profit_sharing_account(
        self,
        pay_sig: Optional[str] = None,
        *,
        offset: Optional[int] = 0,
        limit: Optional[int] = 10,
    ) -> QueryProfitSharingAccountResponse:
        """接口英文名：queryprofitsharingaccount.

        该接口用于查询分账方。

        Args:
            pay_sig (Optional[str]): 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
            offset (Optional[int]): 分账方数据起始位置的偏移量，默认值为0。
            limit (Optional[int]): 返回分账方数据的最大条数，默认值为10。

        Returns:
            QueryProfitSharingAccountResponse: account_list 表示包含多个RetailProfitSharingAccountInfo对象。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_queryprofitsharingaccount.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_queryprofitsharingaccount.md
        """
        return await self.client._b2b_request(
            type(self),
            "/retail/B2b/queryprofitsharingaccount",
            asynchronous=True,
            pay_sig=pay_sig,
            payload=QueryProfitSharingAccountRequest(
                offset=offset, limit=limit
            ).to_payload(),
            result_processor=response_parser(QueryProfitSharingAccountResponse),
        )

    @_legacy_positionals("receiver_account")
    @validate_request
    async def query_profit_sharing_order(
        self,
        pay_sig: Optional[str] = None,
        *,
        out_trade_no: str,
        receiver_type: str,
        receiver_account: str,
    ) -> QueryProfitSharingOrderResponse:
        """接口英文名：queryProfitSharingOrder.

        该接口用于查询分账结果。

        Args:
            pay_sig (Optional[str]): 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
            out_trade_no (str): 支付单 id。
            receiver_type (str): 分账接收方类型。
            receiver_account (str): 分账接收方账号。

        Returns:
            QueryProfitSharingOrderResponse: order_status 表示分帐状态。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_queryprofitsharingorder.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_queryprofitsharingorder.md
        """
        return await self.client._b2b_request(
            type(self),
            "/retail/B2b/queryprofitsharingorder",
            asynchronous=True,
            pay_sig=pay_sig,
            payload=QueryProfitSharingOrderRequest(
                out_trade_no=out_trade_no,
                receiver_type=receiver_type,
                receiver_account=receiver_account,
                mchid=self.client._require_credential("mch_id"),
            ).to_payload(),
            result_processor=response_parser(QueryProfitSharingOrderResponse),
        )

    @renamed_keywords(mchid="mch_id")
    @_legacy_positionals("out_trade_no")
    @validate_request
    async def query_profit_sharing_remain_amt(
        self, pay_sig: Optional[str] = None, *, mch_id: str, out_trade_no: str
    ) -> QueryProfitSharingRemainAmtResponse:
        """接口英文名：queryProfitSharingRemainamt.

        该接口用于查询分账剩余金额。

        Args:
            pay_sig (Optional[str]): 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
            mch_id (str): 子商户id。
            out_trade_no (str): 订单 id。

        Returns:
            QueryProfitSharingRemainAmtResponse: remain_amt 表示冻结金额，单位：分。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_queryprofitsharingremainamt.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_queryprofitsharingremainamt.md
        """
        return await self.client._b2b_request(
            type(self),
            "/retail/B2b/queryprofitsharingremainamt",
            asynchronous=True,
            pay_sig=pay_sig,
            payload=QueryProfitSharingRemainAmtRequest(
                mchid=mch_id, out_trade_no=out_trade_no
            ).to_payload(),
            result_processor=response_parser(QueryProfitSharingRemainAmtResponse),
        )

    @renamed_keywords(mchid="mch_id")
    @_legacy_positionals("payee_id")
    @validate_request
    async def query_refund_profit_sharing_order(
        self,
        pay_sig: Optional[str] = None,
        *,
        out_trade_no: str,
        out_refund_no: str,
        mch_id: str,
        payee_type: str,
        payee_id: str,
    ) -> QueryRefundProfitSharingOrderResponse:
        """接口英文名：queryRefundProfitSharingOrder.

        该接口用于查询分账回退结果。

        Args:
            pay_sig (Optional[str]): 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
            out_trade_no (str): 订单 id。
            out_refund_no (str): 退款单 id。
            mch_id (str): 商户号 id。
            payee_type (str): 退款分账方类型。
            payee_id (str): 退款分账方 id。

        Returns:
            QueryRefundProfitSharingOrderResponse: order_status 表示订单状态。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_queryrefundprofitsharingorder.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_queryrefundprofitsharingorder.md
        """
        return await self.client._b2b_request(
            type(self),
            "/retail/B2b/queryrefundprofitsharingorder",
            asynchronous=True,
            pay_sig=pay_sig,
            payload=QueryRefundProfitSharingOrderRequest(
                out_trade_no=out_trade_no,
                out_refund_no=out_refund_no,
                mchid=mch_id,
                payee_type=payee_type,
                payee_id=payee_id,
            ).to_payload(),
            result_processor=response_parser(QueryRefundProfitSharingOrderResponse),
        )

    @_legacy_positionals("out_withdraw_no")
    @validate_request
    async def query_withdraw(
        self, pay_sig: Optional[str] = None, *, out_withdraw_no: str
    ) -> QueryWithdrawResponse:
        """接口英文名：queryWithdraw.

        该接口用于查询提现状态。

        Args:
            pay_sig (Optional[str]): 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
            out_withdraw_no (str): 外部提现单号。

        Returns:
            QueryWithdrawResponse: 包含 out_withdraw_no、withdraw_amount、status、fail_reason。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_querywithdraw.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_querywithdraw.md
        """
        return await self.client._b2b_request(
            type(self),
            "/retail/B2b/querywithdraw",
            asynchronous=True,
            pay_sig=pay_sig,
            payload=QueryWithdrawRequest(
                mchid=self.client._require_credential("mch_id"),
                out_withdraw_no=out_withdraw_no,
            ).to_payload(),
            result_processor=response_parser(QueryWithdrawResponse),
        )

    @_legacy_positionals("refund_from")
    @validate_request
    async def refund_order(
        self,
        pay_sig: Optional[str] = None,
        *,
        out_refund_no: str,
        refund_amount: int,
        refund_from: int,
        out_trade_no: Optional[str] = None,
        order_id: Optional[str] = None,
        refund_reason: Optional[int] = None,
        description: Optional[str] = None,
    ) -> RefundOrderResponse:
        """接口英文名：refundOrder.

        该接口用于为指定门店订单申请退款。

        Args:
            pay_sig (Optional[str]): 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
            out_refund_no (str): 商户退款单号。
            refund_amount (int): 退款金额。
            refund_from (int): 退款来源，枚举值 1：人工客服退款 2：用户自己退款 3：其他。
            out_trade_no (Optional[str]): 商户订单号。
            order_id (Optional[str]): B2b支付订单号。
            refund_reason (Optional[int]): 退款原因：0 暂无描述，1 产品问题，2 售后问题，3 用户意愿，4 价格问题，5 其他。
            description (Optional[str]): 退款商品描述。

        Returns:
            RefundOrderResponse: 包含 refund_id、out_refund_no、order_id、out_trade_no。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_refundorder.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_refundorder.md
        """
        return await self.client._b2b_request(
            type(self),
            "/retail/B2b/refund",
            asynchronous=True,
            pay_sig=pay_sig,
            payload=RefundOrderRequest(
                mchid=self.client._require_credential("mch_id"),
                out_trade_no=out_trade_no,
                order_id=order_id,
                out_refund_no=out_refund_no,
                refund_amount=refund_amount,
                refund_from=refund_from,
                refund_reason=refund_reason,
                description=description,
            ).to_payload(),
            result_processor=response_parser(RefundOrderResponse),
        )

    @renamed_keywords(mchid="mch_id")
    @_legacy_positionals("refund_amt")
    @validate_request
    async def refund_profit_sharing(
        self,
        pay_sig: Optional[str] = None,
        *,
        out_trade_no: str,
        out_refund_no: str,
        payee_type: str,
        payee_id: str,
        mch_id: str,
        refund_amt: int,
    ) -> StatusResponse:
        """接口英文名：refundProfitSharing.

        该接口用于请求分账回退。

        Args:
            pay_sig (Optional[str]): 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
            out_trade_no (str): 订单 id。
            out_refund_no (str): 退款单 id。
            payee_type (str): 退款分账方类型。
            payee_id (str): 退款分账方 id。
            mch_id (str): 商户号 id。
            refund_amt (int): 退款金额。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_refundprofitsharing.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_refundprofitsharing.md
        """
        return await self.client._b2b_request(
            type(self),
            "/retail/B2b/refundprofitsharing",
            asynchronous=True,
            pay_sig=pay_sig,
            payload=RefundProfitSharingRequest(
                out_trade_no=out_trade_no,
                out_refund_no=out_refund_no,
                payee_type=payee_type,
                payee_id=payee_id,
                mchid=mch_id,
                refund_amt=refund_amt,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def register_only_wqf(self, out_registration_id: str) -> StatusResponse:
        """接口英文名：registerOnlyWqf.

        该接口用于申请开通银行转账。

        Args:
            out_registration_id (str): 订单号，原有进件订单号。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_registeronlywqf.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_registeronlywqf.md
        """
        return await self._arequest(
            "POST",
            "/retail/B2b/registeronlywqf",
            json=RegisterOnlyWqfRequest(
                out_registration_id=out_registration_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def retail_get_mch_order(
        self,
        *,
        out_registration_id: Optional[str] = None,
        page_index: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> RetailGetMchOrderResponse:
        """接口英文名：retailGetMchOrder.

        该接口用于查询商户号开通状态。

        Args:
            out_registration_id (Optional[str]): 订单号，某个特定的进件订单号（不填则表示拉出当前小程序的所有进件单）。
            page_index (Optional[int]): 分页拉取偏移。
            page_size (Optional[int]): 分页拉取总量限制。

        Returns:
            RetailGetMchOrderResponse: 包含 list、total。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_retailgetmchorder.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_retailgetmchorder.md
        """
        return await self._arequest(
            "POST",
            "/retail/B2b/retailgetmchorder",
            json=RetailGetMchOrderRequest(
                out_registration_id=out_registration_id,
                page_index=page_index,
                page_size=page_size,
            ).to_payload(),
            result_processor=response_parser(RetailGetMchOrderResponse),
        )

    @renamed_keywords(merchant_shortname="merchant_short_name")
    @validate_request
    async def retail_register_mch(
        self,
        id_doc_type_num: int,
        account_info: JSON,
        contact_info: JSON,
        business_license: JSON,
        merchant_short_name: str,
        organization_type: bool,
        qualification: JSON,
        open_type: int,
        ext_register_info: JSON,
        client_ip: str,
        *,
        id_card_info: Optional[JSON] = None,
        id_doc_info: Optional[JSON] = None,
        business_addition_desc: Optional[str] = None,
        business_addition_pics: Optional[str] = None,
        launch_poll_task: Optional[bool] = None,
        ignore_same_entity: Optional[bool] = None,
    ) -> RetailRegisterMchResponse:
        """接口英文名：retailRegisterMch.

        该接口用于商户号进件。

        Args:
            id_doc_type_num (int): 法人证件类型：0 或 1 大陆身份证，2 护照，3 香港居民来往内地通行证，4 澳门居民来往内地通行证，5 台湾居民来往大陆通行证。仅 open_type=0 另支持 6 外国人居留证、7 港澳居民证、8 台湾居民证。
            account_info (JSON): 结算银行账户。

                - bank_account_type（str）
                - account_bank（str，开户银行，比如"工商银行"）
                - account_name（str，开户名称）
                - bank_address_code（str，开户银行省市编码，例如"110000"）
                - bank_branch_id（str，开户银行联行号，开户银行全称（含支行）和开户银行联行号二选一）
                - bank_name（str，开户银行全称（含支行））
                - account_number（str，银行帐号）
            contact_info (JSON): 超级管理员信息。

                - contact_type（str）
                - contact_name（str，超级管理员姓名）
                - contact_id_doc_type（str，超级管理员证件类型 当超级管理员类型是经办人时，请上传超级管理员证件类型）
                - contact_id_card_number（str，超级管理员身份证件号码）
                - contact_id_doc_copy（str）
                - contact_id_doc_copy_back（str，超级管理员证件反面照片,当超级管理员类型是经办人时，请上传超级管理员证件的反面照片）
                - contact_id_doc_period_begin（str，超级管理员证件有效期开始时间 当超级管理员类型是经办人时，请上传证件有效期开始时间）
                - contact_id_doc_period_end（str，级管理员证件有效期结束时间 当超级管理员类型是经办人时，请上传证件有效期结束时间）
                - business_authorization_letter（str，业务办理授权函）
                - mobile_phone（str，超级管理员手机,）
                - contact_email（str，超级管理员邮箱,主体类型为"小微商户/个人卖家"可选填，其他主体需必填）
            business_license (JSON): 营业执照。

                - business_license_copy（str）
                - business_license_number（str，证件注册号）
                - merchant_name（str，商户名称）
                - legal_person（str，经营者/法定代表人姓名）
                - company_address（str，注册地址，主体为"党政、机关及事业单位/其他组织"时必填，请填写登记证书的注册地址）
                - business_time（str，营业期限，主体为"党政、机关及事业单位/其他组织"时必填）
                - cert_type（str，1、主体为"政府机关/事业单位/社会组织"时，请上传登记证书类型）
            merchant_short_name (str): 商户名缩写。
            organization_type (bool): 主体类型。
            qualification (JSON): 行业特殊资质资料。

                - qualification_type（str）
                - qualifications（str）
            open_type (int): 开通支付方式。
            ext_register_info (JSON): 补充信息。

                - door_head_file_id（str）
                - store_file_id（str）
                - online_pay_file_id（str）
                - merchant_scale（str，企业规模，枚举值）
                - authorization_letter_file_id（str）
            client_ip (str): 商户 ip 地址。
            id_card_info (Optional[JSON]): 经营者/法人身份证信息。

                - id_card_copy（str）
                - id_card_national（str）
                - id_card_name（str，身份证姓名）
                - id_card_number（str，身份证号码）
                - id_card_valid_time（str，身份证有效期限, 格式如"2026-06-06"、"长期"）
                - id_card_address（str，身份证地址）
                - id_card_valid_time_begin（str，身份证有效期开始日期, 格式如"2026-06-06"）
            id_doc_info (Optional[JSON]): 经营者/法人其他类型证件信息。

                - id_doc_name（str，证件姓名）
                - id_doc_number（str，证件号码）
                - id_doc_copy（str）
                - doc_period_end（str，证件结束日期，格式如"2022-06-06"、"长期"）
                - doc_period_begin（str，证件有效期开始时间，格式如"2022-06-06"）
                - id_doc_address（str，证件居住地址）
                - id_doc_copy_back（str）
            business_addition_desc (Optional[str]): 补充说明。
            business_addition_pics (Optional[str]): 补充材料的图片 ID，可通过上传商户图片接口获取。
            launch_poll_task (Optional[bool]): 是否启动轮询任务。
            ignore_same_entity (Optional[bool]): 是否忽略同主体校验。

        Returns:
            RetailRegisterMchResponse: order_no 表示进件申请单号 可用于查询进件状态。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_retailregistermch.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_retailregistermch.md
        """
        return await self._arequest(
            "POST",
            "/retail/B2b/retailregistermch",
            json=RetailRegisterMchRequest(
                id_doc_type_num=id_doc_type_num,
                id_card_info=id_card_info,
                id_doc_info=id_doc_info,
                account_info=account_info,
                contact_info=contact_info,
                business_license=business_license,
                merchant_shortname=merchant_short_name,
                organization_type=organization_type,
                qualification=qualification,
                business_addition_desc=business_addition_desc,
                business_addition_pics=business_addition_pics,
                open_type=open_type,
                ext_register_info=ext_register_info,
                client_ip=client_ip,
                launch_poll_task=launch_poll_task,
                ignore_same_entity=ignore_same_entity,
            ).to_payload(),
            result_processor=response_parser(RetailRegisterMchResponse),
        )

    @validate_request
    async def retail_upload_mch_file(
        self, file_name: str, file: str
    ) -> RetailUploadMchFileResponse:
        """接口英文名：retailUploadMchFile.

        该接口用于上传商户图片。

        Args:
            file_name (str): 文件名。
            file (str): 文件二进制流的 Base64 编码。

        Returns:
            RetailUploadMchFileResponse: file_id 表示文件 id。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_retailuploadmchfile.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_retailuploadmchfile.md
        """
        return await self._arequest(
            "POST",
            "/retail/B2b/retailuploadmchfile",
            json=RetailUploadMchFileRequest(
                file_name=file_name, file=file
            ).to_payload(),
            result_processor=response_parser(RetailUploadMchFileResponse),
        )

    @validate_request
    async def set_auto_withdraw(
        self,
        pay_sig: Optional[str] = None,
        *,
        status: Optional[int] = None,
        retain_amt: Optional[int] = None,
    ) -> StatusResponse:
        """接口英文名：setautoWithdraw.

        该接口用于发起微信支付自动提现。

        Args:
            pay_sig (Optional[str]): 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
            status (Optional[int]): 自动提现状态。
            retain_amt (Optional[int]): 留存额。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_setautowithdraw.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_setautowithdraw.md
        """
        return await self.client._b2b_request(
            type(self),
            "/retail/B2b/setautowithdraw",
            asynchronous=True,
            pay_sig=pay_sig,
            payload=SetAutoWithdrawRequest(
                mchid=self.client._require_credential("mch_id"),
                status=status,
                retain_amt=retain_amt,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(sub_mchid="sub_mch_id")
    @validate_request
    async def set_mch_profit_rate(
        self, sub_mch_id: str, profit_rate: int
    ) -> StatusResponse:
        """接口英文名：setMchProfitrate.

        该接口用于报名微信支付技术服务费优惠活动。

        Args:
            sub_mch_id (str): 商户号。
            profit_rate (int): 费率 万分比，比如 40 指的是 0.40%。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_setmchprofitrate.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_setmchprofitrate.md
        """
        return await self._arequest(
            "POST",
            "/retail/B2b/setmchprofitrate",
            json=SetMchProfitRateRequest(
                sub_mchid=sub_mch_id, profit_rate=profit_rate
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(sub_mchid="sub_mch_id")
    @validate_request
    async def update_wqf_charge_fee(
        self, sub_mch_id: str, certified_charge_fee_numerator: int
    ) -> UpdateWqfChargeFeeResponse:
        """接口英文名：updateWqfChargeFee.

        该接口用于报名银行转账技术服务费优惠活动。

        Args:
            sub_mch_id (str): 商户号。
            certified_charge_fee_numerator (int): 认证费率分子 认证门店的费率分子，分母统一为10000，certified_charge_fee_numerator 取值范围应该大于等于22，小于等于40。

        Returns:
            UpdateWqfChargeFeeResponse: 包含 merchant_name、certified_charge_fee_numerator、uncertified_charge_fee_numerator。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_updatewqfchargefee.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/bill/api_updatewqfchargefee.md
        """
        return await self._arequest(
            "POST",
            "/retail/B2b/updatewqfchargefee",
            json=UpdateWqfChargeFeeRequest(
                sub_mchid=sub_mch_id,
                certified_charge_fee_numerator=certified_charge_fee_numerator,
            ).to_payload(),
            result_processor=response_parser(UpdateWqfChargeFeeResponse),
        )
