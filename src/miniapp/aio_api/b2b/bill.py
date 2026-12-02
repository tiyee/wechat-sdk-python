# Generated from src/miniapp/api/b2b/bill.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import JSON, renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI, _legacy_positionals
from wechat_sdk.miniapp.models.b2b.bill import (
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


class BillAPI(MiniAppAPI):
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
        """接口英文名：addProfitSharingAccount

        该接口用于添加分账方。

        :param pay_sig: 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
        :type pay_sig: Optional[str]
        :param profit_sharing_relation_type: 分账接收方关系类型。
        :type profit_sharing_relation_type: str
        :param payee_type: 分账接收方类型。
        :type payee_type: str
        :param payee_id: 分账接收方标识。
        :type payee_id: str
        :param payee_name: 分账接收方名称（分账接收方为商户号时必填）。
        :type payee_name: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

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
        """接口英文名：closeB2bOrder

        该接口用于关闭订单。

        :param pay_sig: 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
        :type pay_sig: Optional[str]
        :param out_trade_no: 商户订单号。
        :type out_trade_no: Optional[str]
        :param order_id: B2b支付订单号。
        :type order_id: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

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
        """接口英文名：createProfitSharingOrder

        该接口用于请求分账。

        :param pay_sig: 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
        :type pay_sig: Optional[str]
        :param mch_id: 子商户id。
        :type mch_id: str
        :param out_trade_no: 支付单 id。
        :type out_trade_no: str
        :param profit_fee: 分账费用。
        :type profit_fee: int
        :param receiver_type: 分账接收方类型。
        :type receiver_type: str
        :param receiver_account: 分账接收方账号。
        :type receiver_account: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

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
        """接口英文名：createWqfLink

        该接口用于跳转银行转账页面。

        :param request_no: 银行转账开通单号。
        :type request_no: str
        :returns: CreateWqfLinkResponse 对象，包含 url、expire_time。
        :rtype: CreateWqfLinkResponse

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
        """接口英文名：delProfitSharingAccount

        该接口用于删除分账方。

        :param pay_sig: 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
        :type pay_sig: Optional[str]
        :param payee_type: 分账接收方类型。
        :type payee_type: str
        :param payee_id: 分账接收方标识。
        :type payee_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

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
        """接口英文名：downLoadBill

        该接口用于下载交易账单与资金账单。

        :param pay_sig: 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
        :type pay_sig: Optional[str]
        :param bill_date: 账单日期，格式:yyyymmdd。
        :type bill_date: str
        :returns: DownloadBillResponse 对象，包含 success_bill_url、refund_bill_url、all_bill_url、fund_bill_url 等字段。
        :rtype: DownloadBillResponse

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
        """接口英文名：finishProfitSharingOrder

        该接口用于完成分账。

        :param pay_sig: 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
        :type pay_sig: Optional[str]
        :param mch_id: 子商户id。
        :type mch_id: str
        :param out_trade_no: 订单 id。
        :type out_trade_no: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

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
        """接口英文名：getAppKey

        该接口用于获取密钥AppKey。

        :returns: GetAppKeyResponse 对象，包含 app_key、sandbox_app_key。
        :rtype: GetAppKeyResponse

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
        """接口英文名：getMchBalance

        该接口用于查询账户余额。

        :param pay_sig: 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
        :type pay_sig: Optional[str]
        :returns: GetMchBalanceResponse 对象中的 balance_list 表示账户资金。
        :rtype: GetMchBalanceResponse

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
        """接口英文名：getMchInfo

        该接口用于获取小程序下所有商户的信息。

        :returns: GetMchInfoResponse 对象，包含 mch_list、total。
        :rtype: GetMchInfoResponse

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
        """接口英文名：getOrder

        该接口用于按微信 B2B 订单号或商户订单号查询指定订单。

        :param pay_sig: 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
        :type pay_sig: Optional[str]
        :param out_trade_no: 商户订单号（6 至 32 个字符），与 order_id 二选一。
        :type out_trade_no: Optional[str]
        :param order_id: B2B 支付订单号（1 至 32 个字符），与 out_trade_no 二选一。
        :type order_id: Optional[str]
        :returns: GetOrderResponse 对象，包含 mch_id、out_trade_no、order_id、pay_status 等字段。
        :rtype: GetOrderResponse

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
        """接口英文名：getRefund

        该接口用于查询退款。

        :param pay_sig: 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
        :type pay_sig: Optional[str]
        :param out_refund_no: 商户退款单号。
        :type out_refund_no: str
        :param refund_id: B2b支付退款单号。
        :type refund_id: Optional[str]
        :returns: GetRefundResponse 对象，包含 refund_id、out_refund_no、order_id、out_trade_no 等字段。
        :rtype: GetRefundResponse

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
        """接口英文名：getWqfChargeFee

        该接口用于查询银行转账的技术服务费率。

        :param sub_mch_id: 商户号。
        :type sub_mch_id: str
        :returns: GetWqfChargeFeeResponse 对象，包含 merchant_name、certified_charge_fee_numerator、uncertified_charge_fee_numerator。
        :rtype: GetWqfChargeFeeResponse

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
        """接口英文名：manualWithdraw

        该接口用于发起手动提现。

        :param pay_sig: 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
        :type pay_sig: Optional[str]
        :param withdraw_amount: 提现金额，单位为分，金额需大于0。
        :type withdraw_amount: int
        :param out_withdraw_no: 外部提现单号。
        :type out_withdraw_no: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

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
        """接口英文名：queryprofitsharingaccount

        该接口用于查询分账方。

        :param pay_sig: 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
        :type pay_sig: Optional[str]
        :param offset: 分账方数据起始位置的偏移量，默认值为0。
        :type offset: Optional[int]
        :param limit: 返回分账方数据的最大条数，默认值为10。
        :type limit: Optional[int]
        :returns: QueryProfitSharingAccountResponse 对象中的 account_list 表示包含多个RetailProfitSharingAccountInfo对象。
        :rtype: QueryProfitSharingAccountResponse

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
        """接口英文名：queryProfitSharingOrder

        该接口用于查询分账结果。

        :param pay_sig: 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
        :type pay_sig: Optional[str]
        :param out_trade_no: 支付单 id。
        :type out_trade_no: str
        :param receiver_type: 分账接收方类型。
        :type receiver_type: str
        :param receiver_account: 分账接收方账号。
        :type receiver_account: str
        :returns: QueryProfitSharingOrderResponse 对象中的 order_status 表示分帐状态。
        :rtype: QueryProfitSharingOrderResponse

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
        """接口英文名：queryProfitSharingRemainamt

        该接口用于查询分账剩余金额。

        :param pay_sig: 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
        :type pay_sig: Optional[str]
        :param mch_id: 子商户id。
        :type mch_id: str
        :param out_trade_no: 订单 id。
        :type out_trade_no: str
        :returns: QueryProfitSharingRemainAmtResponse 对象中的 remain_amt 表示冻结金额，单位：分。
        :rtype: QueryProfitSharingRemainAmtResponse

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
        """接口英文名：queryRefundProfitSharingOrder

        该接口用于查询分账回退结果。

        :param pay_sig: 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
        :type pay_sig: Optional[str]
        :param out_trade_no: 订单 id。
        :type out_trade_no: str
        :param out_refund_no: 退款单 id。
        :type out_refund_no: str
        :param mch_id: 商户号 id。
        :type mch_id: str
        :param payee_type: 退款分账方类型。
        :type payee_type: str
        :param payee_id: 退款分账方 id。
        :type payee_id: str
        :returns: QueryRefundProfitSharingOrderResponse 对象中的 order_status 表示订单状态。
        :rtype: QueryRefundProfitSharingOrderResponse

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
        """接口英文名：queryWithdraw

        该接口用于查询提现状态。

        :param pay_sig: 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
        :type pay_sig: Optional[str]
        :param out_withdraw_no: 外部提现单号。
        :type out_withdraw_no: str
        :returns: QueryWithdrawResponse 对象，包含 out_withdraw_no、withdraw_amount、status、fail_reason。
        :rtype: QueryWithdrawResponse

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
        """接口英文名：refundOrder

        该接口用于为指定门店订单申请退款。

        :param pay_sig: 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
        :type pay_sig: Optional[str]
        :param out_refund_no: 商户退款单号。
        :type out_refund_no: str
        :param refund_amount: 退款金额。
        :type refund_amount: int
        :param refund_from: 退款来源，枚举值 1：人工客服退款 2：用户自己退款 3：其他。
        :type refund_from: int
        :param out_trade_no: 商户订单号。
        :type out_trade_no: Optional[str]
        :param order_id: B2b支付订单号。
        :type order_id: Optional[str]
        :param refund_reason: 退款原因：0 暂无描述，1 产品问题，2 售后问题，3 用户意愿，4 价格问题，5 其他。
        :type refund_reason: Optional[int]
        :param description: 退款商品描述。
        :type description: Optional[str]
        :returns: RefundOrderResponse 对象，包含 refund_id、out_refund_no、order_id、out_trade_no。
        :rtype: RefundOrderResponse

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
        """接口英文名：refundProfitSharing

        该接口用于请求分账回退。

        :param pay_sig: 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
        :type pay_sig: Optional[str]
        :param out_trade_no: 订单 id。
        :type out_trade_no: str
        :param out_refund_no: 退款单 id。
        :type out_refund_no: str
        :param payee_type: 退款分账方类型。
        :type payee_type: str
        :param payee_id: 退款分账方 id。
        :type payee_id: str
        :param mch_id: 商户号 id。
        :type mch_id: str
        :param refund_amt: 退款金额。
        :type refund_amt: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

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
        """接口英文名：registerOnlyWqf

        该接口用于申请开通银行转账。

        :param out_registration_id: 订单号，原有进件订单号。
        :type out_registration_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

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
        """接口英文名：retailGetMchOrder

        该接口用于查询商户号开通状态。

        :param out_registration_id: 订单号，某个特定的进件订单号（不填则表示拉出当前小程序的所有进件单）。
        :type out_registration_id: Optional[str]
        :param page_index: 分页拉取偏移。
        :type page_index: Optional[int]
        :param page_size: 分页拉取总量限制。
        :type page_size: Optional[int]
        :returns: RetailGetMchOrderResponse 对象，包含 list、total。
        :rtype: RetailGetMchOrderResponse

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
        """接口英文名：retailRegisterMch

        该接口用于商户号进件。

        :param id_doc_type_num: 法人证件类型：0 或 1 大陆身份证，2 护照，3 香港居民来往内地通行证，4 澳门居民来往内地通行证，5 台湾居民来往大陆通行证。仅 open_type=0 另支持 6 外国人居留证、7 港澳居民证、8 台湾居民证。
        :type id_doc_type_num: int
        :param account_info: 结算银行账户。

            - bank_account_type（str）
            - account_bank（str，开户银行，比如"工商银行"）
            - account_name（str，开户名称）
            - bank_address_code（str，开户银行省市编码，例如"110000"）
            - bank_branch_id（str，开户银行联行号，开户银行全称（含支行）和开户银行联行号二选一）
            - bank_name（str，开户银行全称（含支行））
            - account_number（str，银行帐号）

        :type account_info: JSON
        :param contact_info: 超级管理员信息。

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

        :type contact_info: JSON
        :param business_license: 营业执照。

            - business_license_copy（str）
            - business_license_number（str，证件注册号）
            - merchant_name（str，商户名称）
            - legal_person（str，经营者/法定代表人姓名）
            - company_address（str，注册地址，主体为"党政、机关及事业单位/其他组织"时必填，请填写登记证书的注册地址）
            - business_time（str，营业期限，主体为"党政、机关及事业单位/其他组织"时必填）
            - cert_type（str，1、主体为"政府机关/事业单位/社会组织"时，请上传登记证书类型）

        :type business_license: JSON
        :param merchant_short_name: 商户名缩写。
        :type merchant_short_name: str
        :param organization_type: 主体类型。
        :type organization_type: bool
        :param qualification: 行业特殊资质资料。

            - qualification_type（str）
            - qualifications（str）

        :type qualification: JSON
        :param open_type: 开通支付方式。
        :type open_type: int
        :param ext_register_info: 补充信息。

            - door_head_file_id（str）
            - store_file_id（str）
            - online_pay_file_id（str）
            - merchant_scale（str，企业规模，枚举值）
            - authorization_letter_file_id（str）

        :type ext_register_info: JSON
        :param client_ip: 商户 ip 地址。
        :type client_ip: str
        :param id_card_info: 经营者/法人身份证信息。

            - id_card_copy（str）
            - id_card_national（str）
            - id_card_name（str，身份证姓名）
            - id_card_number（str，身份证号码）
            - id_card_valid_time（str，身份证有效期限, 格式如"2026-06-06"、"长期"）
            - id_card_address（str，身份证地址）
            - id_card_valid_time_begin（str，身份证有效期开始日期, 格式如"2026-06-06"）

        :type id_card_info: Optional[JSON]
        :param id_doc_info: 经营者/法人其他类型证件信息。

            - id_doc_name（str，证件姓名）
            - id_doc_number（str，证件号码）
            - id_doc_copy（str）
            - doc_period_end（str，证件结束日期，格式如"2022-06-06"、"长期"）
            - doc_period_begin（str，证件有效期开始时间，格式如"2022-06-06"）
            - id_doc_address（str，证件居住地址）
            - id_doc_copy_back（str）

        :type id_doc_info: Optional[JSON]
        :param business_addition_desc: 补充说明。
        :type business_addition_desc: Optional[str]
        :param business_addition_pics: 补充材料 材料图片id可通过上传商户图片API获取获取。
        :type business_addition_pics: Optional[str]
        :param launch_poll_task: 是否启动轮询任务。
        :type launch_poll_task: Optional[bool]
        :param ignore_same_entity: 是否忽略同主体校验。
        :type ignore_same_entity: Optional[bool]
        :returns: RetailRegisterMchResponse 对象中的 order_no 表示进件申请单号 可用于查询进件状态。
        :rtype: RetailRegisterMchResponse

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
        """接口英文名：retailUploadMchFile

        该接口用于上传商户图片。

        :param file_name: 文件名。
        :type file_name: str
        :param file: 文件二进制流的 Base64 编码。
        :type file: str
        :returns: RetailUploadMchFileResponse 对象中的 file_id 表示文件 id。
        :rtype: RetailUploadMchFileResponse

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
        """接口英文名：setautoWithdraw

        该接口用于发起微信支付自动提现。

        :param pay_sig: 支付签名，省略时由 Client 使用 B2B 商户密钥计算。
        :type pay_sig: Optional[str]
        :param status: 自动提现状态。
        :type status: Optional[int]
        :param retain_amt: 留存额。
        :type retain_amt: Optional[int]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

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
        """接口英文名：setMchProfitrate

        该接口用于报名微信支付技术服务费优惠活动。

        :param sub_mch_id: 商户号。
        :type sub_mch_id: str
        :param profit_rate: 费率 万分比，比如 40 指的是 0.40%。
        :type profit_rate: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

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
        """接口英文名：updateWqfChargeFee

        该接口用于报名银行转账技术服务费优惠活动。

        :param sub_mch_id: 商户号。
        :type sub_mch_id: str
        :param certified_charge_fee_numerator: 认证费率分子 认证门店的费率分子，分母统一为10000，certified_charge_fee_numerator 取值范围应该大于等于22，小于等于40。
        :type certified_charge_fee_numerator: int
        :returns: UpdateWqfChargeFeeResponse 对象，包含 merchant_name、certified_charge_fee_numerator、uncertified_charge_fee_numerator。
        :rtype: UpdateWqfChargeFeeResponse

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
