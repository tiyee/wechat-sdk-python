from typing import Any, List, Optional

from wechat_sdk.core.models import EmptyRequest
from wechat_sdk.core.request import JSON, parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.virtual_payment import (
    BindTransferAccoutRequest,
    CancelCurrencyPayRequest,
    CancelCurrencyPayResponse,
    CancelSubscribeContractRequest,
    CompleteComplaintRequest,
    CreateFundsBillRequest,
    CreateFundsBillResponse,
    CreateWithdrawOrderRequest,
    CreateWithdrawOrderResponse,
    CurrencyPayRequest,
    CurrencyPayResponse,
    DownLoadAdverfundsOrderRequest,
    DownLoadAdverfundsOrderResponse,
    DownLoadBillRequest,
    DownLoadBillResponse,
    DownLoadIosSetTlementBillRequest,
    DownLoadIosSetTlementBillResponse,
    GetComplaintDetailRequest,
    GetComplaintDetailResponse,
    GetComplaintListRequest,
    GetComplaintListResponse,
    GetNegotiationHistoryRequest,
    GetNegotiationHistoryResponse,
    GetUploadFileSignRequest,
    GetUploadFileSignResponse,
    NotifyProvideGoodsRequest,
    PaymentSignatureParams,
    PresentCurrencyRequest,
    PresentCurrencyResponse,
    QueryAdverFundsRequest,
    QueryAdverFundsResponse,
    QueryBizBalanceRequest,
    QueryBizBalanceResponse,
    QueryDownLoadOrderRequest,
    QueryDownLoadOrderResponse,
    QueryFundsBillRequest,
    QueryFundsBillResponse,
    QueryOrderIdByIosOrderRequest,
    QueryOrderIdByIosOrderResponse,
    QueryOrderRequest,
    QueryOrderResponse,
    QueryPublishGoodsRequest,
    QueryPublishGoodsResponse,
    QueryPunishmentReasonsResponse,
    QueryRecoverBillRequest,
    QueryRecoverBillResponse,
    QuerySubscribeContractRequest,
    QuerySubscribeContractResponse,
    QueryTransferAccountRequest,
    QueryTransferAccountResponse,
    QueryUploadGoodsRequest,
    QueryUploadGoodsResponse,
    QueryUserBalanceRequest,
    QueryUserBalanceResponse,
    QueryWithdrawOrderRequest,
    QueryWithdrawOrderResponse,
    RefundOrderRequest,
    RefundOrderResponse,
    ResponseComplaintRequest,
    SendSubscribePrePaymentRequest,
    StartDownLoadOrderRequest,
    StartDownLoadOrderResponse,
    StartPublishGoodsRequest,
    StartUploadGoodsRequest,
    StatusResponse,
    SubmitSubscribePayOrderRequest,
    UploadVpFileRequest,
    UploadVpFileResponse,
    UserPaymentSignatureParams,
)


class VirtualPaymentAPI(MiniAppAPI):
    DOWNLOAD_HOSTS = (
        "api.weixin.qq.com",
        "api.mch.weixin.qq.com",
        "api2.mch.weixin.qq.com",
    )

    @validate_request
    def bind_transfer_accout(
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
        return self._request(
            "POST",
            "/xpay/bind_transfer_accout",
            json=BindTransferAccoutRequest(
                transfer_account_uid=transfer_account_uid,
                transfer_account_org_name=transfer_account_org_name,
                env=env,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def cancel_currency_pay(
        self,
        openid: str,
        env: int,
        user_ip: str,
        pay_order_id: str,
        order_id: str,
        amount: int,
        *,
        signature: Optional[str] = None,
        pay_sig: Optional[str] = None,
        session_key: Optional[str] = None,
    ) -> AccountResponse[CancelCurrencyPayResponse]:
        """接口英文名：cancel_currency_pay

        该接口用于代币支付退款。

        :param openid: 用户的openid。
        :type openid: str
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
        :returns: CancelCurrencyPayResponse 对象中的 order_id 表示退款订单号。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CancelCurrencyPayResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_cancel_currency_pay.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_cancel_currency_pay.md
        """
        return self._xpay(
            "/xpay/cancel_currency_pay",
            CancelCurrencyPayRequest(
                openid=openid,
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
            result_processor=account_response_parser(CancelCurrencyPayResponse),
        )

    @validate_request
    def cancel_subscribe_contract(
        self,
        openid: str,
        termination_reason: str,
        product_id: str,
        out_contract_code: str,
        *,
        pay_sig: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：cancel_subscribe_contract

        该接口用于商家解约。

        :param openid: 用户的openid。
        :type openid: str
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
        return self._xpay(
            "/xpay/cancel_subscribe_contract",
            CancelSubscribeContractRequest(
                openid=openid,
                termination_reason=termination_reason,
                product_id=product_id,
                out_contract_code=out_contract_code,
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def complete_complaint(
        self,
        env: int,
        complaint_id: str,
        *,
        pay_sig: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：complete_complaint

        该接口用于完成投诉处理。

        :param env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        :type env: int
        :param complaint_id: 投诉id，获取投诉列表接口返回。
        :type complaint_id: str
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_complete_complaint.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_complete_complaint.md
        """
        return self._xpay(
            "/xpay/complete_complaint",
            CompleteComplaintRequest(env=env, complaint_id=complaint_id).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def create_funds_bill(
        self,
        transfer_amount: int,
        transfer_account_uid: int,
        transfer_account_name: str,
        transfer_account_agency_id: int,
        request_id: str,
        settle_begin: int,
        settle_end: int,
        env: int,
        authorize_advertise: int,
        fund_type: int,
    ) -> AccountResponse[CreateFundsBillResponse]:
        """接口英文名：create_funds_bill

        该接口用于充值广告金。

        :param transfer_amount: 充值金额，单位分。
        :type transfer_amount: int
        :param transfer_account_uid: 充值账户 uid。
        :type transfer_account_uid: int
        :param transfer_account_name: 充值账户名称。
        :type transfer_account_name: str
        :param transfer_account_agency_id: 充值账户服务商账号 id。
        :type transfer_account_agency_id: int
        :param request_id: 用户定义每一次请求的唯一 id，相同 id 的不同请求视为重复请求(不超过 1024 个字符)。
        :type request_id: str
        :param settle_begin: 充值所使用的广告金对应的结算周期开始时间，unix秒级时间戳。
        :type settle_begin: int
        :param settle_end: 充值所使用的广告金对应的结算周期结束时间，unix秒级时间戳。
        :type settle_end: int
        :param env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        :type env: int
        :param authorize_advertise: 是否授权广告数据, 0:否，1:是。
        :type authorize_advertise: int
        :param fund_type: 广告金发放原因， 0:通用赠送，1:广告激励，2:定向激励。
        :type fund_type: int
        :returns: CreateFundsBillResponse 对象中的 bill_id 表示充值单 id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CreateFundsBillResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_create_funds_bill.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_create_funds_bill.md
        """
        return self._request(
            "POST",
            "/xpay/create_funds_bill",
            json=CreateFundsBillRequest(
                transfer_amount=transfer_amount,
                transfer_account_uid=transfer_account_uid,
                transfer_account_name=transfer_account_name,
                transfer_account_agency_id=transfer_account_agency_id,
                request_id=request_id,
                settle_begin=settle_begin,
                settle_end=settle_end,
                env=env,
                authorize_advertise=authorize_advertise,
                fund_type=fund_type,
            ).to_payload(),
            result_processor=account_response_parser(CreateFundsBillResponse),
        )

    @validate_request
    def create_withdraw_order(
        self,
        withdraw_no: str,
        env: int,
        *,
        withdraw_amount: Optional[str] = None,
        pay_sig: Optional[str] = None,
    ) -> AccountResponse[CreateWithdrawOrderResponse]:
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
        :returns: CreateWithdrawOrderResponse 对象，包含 withdraw_no、wx_withdraw_no。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CreateWithdrawOrderResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_create_withdraw_order.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_create_withdraw_order.md
        """
        return self._xpay(
            "/xpay/create_withdraw_order",
            CreateWithdrawOrderRequest(
                withdraw_no=withdraw_no, withdraw_amount=withdraw_amount, env=env
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=account_response_parser(CreateWithdrawOrderResponse),
        )

    @validate_request
    def currency_pay(
        self,
        *,
        signature: Optional[str] = None,
        pay_sig: Optional[str] = None,
        openid: Optional[str] = None,
        env: Optional[int] = None,
        user_ip: Optional[str] = None,
        amount: Optional[int] = None,
        order_id: Optional[str] = None,
        payitem: Optional[str] = None,
        remark: Optional[str] = None,
        session_key: Optional[str] = None,
    ) -> AccountResponse[CurrencyPayResponse]:
        """接口英文名：currency_pay

        该接口用于扣减代币。

        :param signature: 用户态签名。
        :type signature: Optional[str]
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :param openid: 用户的openid。
        :type openid: Optional[str]
        :param env: 0-正式环境 1-沙箱环境。
        :type env: Optional[int]
        :param user_ip: 用户ip，例如:1.1.1.1。
        :type user_ip: Optional[str]
        :param amount: 支付的代币数量。
        :type amount: Optional[int]
        :param order_id: 订单号。
        :type order_id: Optional[str]
        :param payitem: 物品信息。
        :type payitem: Optional[str]
        :param remark: 备注。
        :type remark: Optional[str]
        :param session_key: 当前用户会话密钥。
        :type session_key: Optional[str]
        :returns: CurrencyPayResponse 对象，包含 order_id、balance、used_present_amount。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CurrencyPayResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_currency_pay.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_currency_pay.md
        """
        return self._xpay(
            "/xpay/currency_pay",
            CurrencyPayRequest(
                openid=openid,
                env=env,
                user_ip=user_ip,
                amount=amount,
                order_id=order_id,
                payitem=payitem,
                remark=remark,
            ).to_payload(),
            parse_query(
                UserPaymentSignatureParams, {"signature": signature, "pay_sig": pay_sig}
            ),
            session_key=session_key,
            user_signature=True,
            result_processor=account_response_parser(CurrencyPayResponse),
        )

    @validate_request
    def download_adverfunds_order(
        self, fund_id: str, env: int
    ) -> AccountResponse[DownLoadAdverfundsOrderResponse]:
        """接口英文名：download_adverfunds_order

        该接口用于下载广告金对应的商户订单信息。

        :param fund_id: 广告金发放ID。
        :type fund_id: str
        :param env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        :type env: int
        :returns: DownLoadAdverfundsOrderResponse 对象中的 url 表示订单下载链接。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[DownLoadAdverfundsOrderResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_download_adverfunds_order.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_download_adverfunds_order.md
        """
        return self._request(
            "POST",
            "/xpay/download_adverfunds_order",
            json=DownLoadAdverfundsOrderRequest(fund_id=fund_id, env=env).to_payload(),
            result_processor=self._with_download_urls(
                account_response_parser(DownLoadAdverfundsOrderResponse), "url"
            ),
        )

    @validate_request
    def download_bill(
        self,
        begin_ds: int,
        end_ds: int,
        *,
        pay_sig: Optional[str] = None,
    ) -> AccountResponse[DownLoadBillResponse]:
        """接口英文名：download_bill

        该接口用于下载小程序账单。

        :param begin_ds: 起始时间（如20230801）。
        :type begin_ds: int
        :param end_ds: 截止时间（如20230810）。
        :type end_ds: int
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: DownLoadBillResponse 对象中的 url 表示下载地址（有效时间为半小时，失效后需重新获取）。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[DownLoadBillResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_download_bill.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_download_bill.md
        """
        return self._xpay(
            "/xpay/download_bill",
            DownLoadBillRequest(begin_ds=begin_ds, end_ds=end_ds).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=self._with_download_urls(
                account_response_parser(DownLoadBillResponse), "url"
            ),
        )

    @validate_request
    def download_ios_settlement_bill(
        self,
        start_month: str,
        end_month: str,
        *,
        pay_sig: Optional[str] = None,
    ) -> AccountResponse[DownLoadIosSetTlementBillResponse]:
        """接口英文名：download_ios_settlement_bill

        该接口用于下载虚拟支付ios月结账单。

        :param start_month: 开始月份，格式 YYYYMM。
        :type start_month: str
        :param end_month: 结束月份，格式 YYYYMM。
        :type end_month: str
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: DownLoadIosSetTlementBillResponse 对象中的 bill_list 表示结算单列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[DownLoadIosSetTlementBillResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_download_ios_settlement_bill.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_download_ios_settlement_bill.md
        """
        return self._xpay(
            "/xpay/download_ios_settlement_bill",
            DownLoadIosSetTlementBillRequest(
                start_month=start_month, end_month=end_month
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=self._with_download_urls(
                account_response_parser(DownLoadIosSetTlementBillResponse),
                "bill_list.bill_url",
            ),
        )

    @validate_request
    def get_complaint_detail(
        self,
        env: int,
        complaint_id: str,
        *,
        pay_sig: Optional[str] = None,
    ) -> AccountResponse[GetComplaintDetailResponse]:
        """接口英文名：get_complaint_detail

        该接口用于获取投诉详情。

        :param env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        :type env: int
        :param complaint_id: 投诉id，get_complaint_list接口返回。
        :type complaint_id: str
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: GetComplaintDetailResponse 对象中的 complaint 表示与get_complaint_list接口的complaints一致。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetComplaintDetailResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_get_complaint_detail.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_get_complaint_detail.md
        """
        return self._xpay(
            "/xpay/get_complaint_detail",
            GetComplaintDetailRequest(env=env, complaint_id=complaint_id).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=account_response_parser(GetComplaintDetailResponse),
        )

    @validate_request
    def get_complaint_list(
        self,
        env: int,
        begin_date: str,
        end_date: str,
        offset: int,
        limit: int,
        *,
        pay_sig: Optional[str] = None,
    ) -> AccountResponse[GetComplaintListResponse]:
        """接口英文名：get_complaint_list

        该接口用于获取投诉列表。

        :param env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        :type env: int
        :param begin_date: 筛选开始时间，格式为yyyy-mm-dd,如"2023-01-01"。
        :type begin_date: str
        :param end_date: 筛选结束时间，格式为yyyy-mm-dd,如"2023-01-01"。
        :type end_date: str
        :param offset: 筛选偏移，从0开始。
        :type offset: int
        :param limit: 筛选最多返回条数。
        :type limit: int
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: GetComplaintListResponse 对象，包含 total、complaints。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetComplaintListResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_get_complaint_list.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_get_complaint_list.md
        """
        return self._xpay(
            "/xpay/get_complaint_list",
            GetComplaintListRequest(
                env=env,
                begin_date=begin_date,
                end_date=end_date,
                offset=offset,
                limit=limit,
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=account_response_parser(GetComplaintListResponse),
        )

    @validate_request
    def get_negotiation_history(
        self,
        env: int,
        complaint_id: str,
        offset: int,
        limit: int,
        *,
        pay_sig: Optional[str] = None,
    ) -> AccountResponse[GetNegotiationHistoryResponse]:
        """接口英文名：get_negotiation_history

        该接口用于获取协商历史。

        :param env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        :type env: int
        :param complaint_id: 投诉id，get_complaint_list接口返回。
        :type complaint_id: str
        :param offset: 筛选偏移，从0开始。
        :type offset: int
        :param limit: 筛选最多返回条数。
        :type limit: int
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: GetNegotiationHistoryResponse 对象，包含 total、history。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetNegotiationHistoryResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_get_negotiation_history.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_get_negotiation_history.md
        """
        return self._xpay(
            "/xpay/get_negotiation_history",
            GetNegotiationHistoryRequest(
                env=env, complaint_id=complaint_id, offset=offset, limit=limit
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=account_response_parser(GetNegotiationHistoryResponse),
        )

    @validate_request
    def get_upload_file_sign(
        self,
        env: int,
        wxpay_url: str,
        convert_cos: bool,
        complaint_id: str,
        *,
        pay_sig: Optional[str] = None,
    ) -> AccountResponse[GetUploadFileSignResponse]:
        """接口英文名：get_upload_file_sign

        该接口用于获取微信支付反馈投诉图片的签名头部。

        :param env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        :type env: int
        :param wxpay_url: 微信支付的图片地址格式为"。
        :type wxpay_url: str
        :param convert_cos: 是否转存到cos，转存后可以获得图片的临时下载地址，30分钟有效。
        :type convert_cos: bool
        :param complaint_id: 对应的反馈投诉id。
        :type complaint_id: str
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: GetUploadFileSignResponse 对象中的 cos_url 表示当convert_cos为true时才有意义，返回转存后的url地址，30分钟有效。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetUploadFileSignResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_get_upload_file_sign.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_get_upload_file_sign.md
        """
        return self._xpay(
            "/xpay/get_upload_file_sign",
            GetUploadFileSignRequest(
                env=env,
                wxpay_url=wxpay_url,
                convert_cos=convert_cos,
                complaint_id=complaint_id,
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=self._with_download_urls(
                account_response_parser(GetUploadFileSignResponse), "cos_url"
            ),
        )

    @validate_request
    def notify_provide_goods(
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
        return self._request(
            "POST",
            "/xpay/notify_provide_goods",
            json=NotifyProvideGoodsRequest(
                order_id=order_id, wx_order_id=wx_order_id, env=env
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def present_currency(
        self,
        openid: str,
        env: int,
        order_id: str,
        amount: int,
        *,
        pay_sig: Optional[str] = None,
    ) -> AccountResponse[PresentCurrencyResponse]:
        """接口英文名：present_currency

        该接口用于代币赠送。

        :param openid: 用户的openid。
        :type openid: str
        :param env: 0-正式环境 1-沙箱环境。
        :type env: int
        :param order_id: 赠送单号。
        :type order_id: str
        :param amount: 赠送金额。
        :type amount: int
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: PresentCurrencyResponse 对象，包含 balance、order_id、present_balance。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[PresentCurrencyResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_present_currency.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_present_currency.md
        """
        return self._xpay(
            "/xpay/present_currency",
            PresentCurrencyRequest(
                openid=openid, env=env, order_id=order_id, amount=amount
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=account_response_parser(PresentCurrencyResponse),
        )

    @validate_request
    def query_adver_funds(
        self,
        *,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        filter: Optional[JSON] = None,
        env: Optional[int] = None,
    ) -> AccountResponse[QueryAdverFundsResponse]:
        """接口英文名：query_adver_funds

        该接口用于查询广告金发放记录。

        :param page: 查询页码，不小于 1。
        :type page: Optional[int]
        :param page_size: 每页记录数量。
        :type page_size: Optional[int]
        :param filter: 查询过滤条件。

            - settle_begin（数值，查询结算周期开始时间，unix秒级时间戳）
            - settle_end（数值，查询结算周期结束时间，unix秒级时间戳）
            - fund_type（数值，(可选)广告金发放原因， 0:通用赠送，1:广告激励，2:定向激励）

        :type filter: Optional[JSON]
        :param env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        :type env: Optional[int]
        :returns: QueryAdverFundsResponse 对象，包含 adver_funds_list、total_page。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[QueryAdverFundsResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_adver_funds.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_adver_funds.md
        """
        return self._request(
            "POST",
            "/xpay/query_adver_funds",
            json=QueryAdverFundsRequest(
                page=page, page_size=page_size, filter=filter, env=env
            ).to_payload(),
            result_processor=account_response_parser(QueryAdverFundsResponse),
        )

    @validate_request
    def query_biz_balance(
        self,
        env: int,
        *,
        pay_sig: Optional[str] = None,
    ) -> AccountResponse[QueryBizBalanceResponse]:
        """接口英文名：query_biz_balance

        该接口用于查询商家账户可提现余额。

        :param env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        :type env: int
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: QueryBizBalanceResponse 对象中的 balance_available 表示可提现余额。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[QueryBizBalanceResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_biz_balance.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_biz_balance.md
        """
        return self._xpay(
            "/xpay/query_biz_balance",
            QueryBizBalanceRequest(env=env).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=account_response_parser(QueryBizBalanceResponse),
        )

    @validate_request
    def query_download_order(
        self,
        task_id: str,
        env: int,
        *,
        pay_sig: Optional[str] = None,
    ) -> AccountResponse[QueryDownLoadOrderResponse]:
        """接口英文名：query_download_order

        该接口用于查询下载订单任务。

        :param task_id: 下载任务 ID，由 StartDownloadOrder 接口返回。
        :type task_id: str
        :param env: 环境标识：0=现网 /1=沙箱（用于基类签名校验）。
        :type env: int
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: QueryDownLoadOrderResponse 对象，包含 task_id、status、download_url、expire_at。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[QueryDownLoadOrderResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_download_order.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_download_order.md
        """
        return self._xpay(
            "/xpay/query_download_order",
            QueryDownLoadOrderRequest(task_id=task_id, env=env).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=self._with_download_urls(
                account_response_parser(QueryDownLoadOrderResponse), "download_url"
            ),
        )

    @validate_request
    def query_funds_bill(
        self, page: int, page_size: int, filter: JSON, env: int
    ) -> AccountResponse[QueryFundsBillResponse]:
        """接口英文名：query_funds_bill

        该接口用于查询广告金充值记录。

        :param page: 查询页码，不小于 1。
        :type page: int
        :param page_size: 每页记录数量。
        :type page_size: int
        :param filter: 查询过滤条件。

            - oper_time_begin（数值，查询充值开始时间，unix秒级时间戳）
            - oper_time_end（数值，查询充值结束时间，unix秒级时间戳）
            - bill_id（str，(可选)广告金充值单 ID）
            - request_id（str）

        :type filter: JSON
        :param env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        :type env: int
        :returns: QueryFundsBillResponse 对象，包含 bill_list、total_page。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[QueryFundsBillResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_funds_bill.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_funds_bill.md
        """
        return self._request(
            "POST",
            "/xpay/query_funds_bill",
            json=QueryFundsBillRequest(
                page=page, page_size=page_size, filter=filter, env=env
            ).to_payload(),
            result_processor=account_response_parser(QueryFundsBillResponse),
        )

    @validate_request
    def query_order(
        self,
        openid: str,
        env: int,
        *,
        pay_sig: Optional[str] = None,
        order_id: Optional[str] = None,
        wx_order_id: Optional[str] = None,
    ) -> AccountResponse[QueryOrderResponse]:
        """接口英文名：query_order

        该接口用于查询创建的订单。

        :param openid: 用户的openid。
        :type openid: str
        :param env: 0-正式环境 1-沙箱环境。
        :type env: int
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :param order_id: 创建的订单号。
        :type order_id: Optional[str]
        :param wx_order_id: 微信内部单号(与order_id二选一)。
        :type wx_order_id: Optional[str]
        :returns: QueryOrderResponse 对象中的 order 表示订单信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[QueryOrderResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_order.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_order.md
        """
        return self._xpay(
            "/xpay/query_order",
            QueryOrderRequest(
                openid=openid, env=env, order_id=order_id, wx_order_id=wx_order_id
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=account_response_parser(QueryOrderResponse),
        )

    @validate_request
    def query_order_id_by_ios_order(
        self,
        ios_order_id: Any,
        *,
        pay_sig: Optional[str] = None,
    ) -> AccountResponse[QueryOrderIdByIosOrderResponse]:
        """接口英文名：query_order_id_by_ios_order

        该接口用于查询苹果订单对应单号。

        :param ios_order_id: ios 订单侧订单号。
        :type ios_order_id: Any
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: QueryOrderIdByIosOrderResponse 对象中的 order_info_list 表示查询到的订单列表，可能为空数组。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[QueryOrderIdByIosOrderResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_order_id_by_ios_order.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_order_id_by_ios_order.md
        """
        return self._xpay(
            "/xpay/query_order_id_by_ios_order",
            QueryOrderIdByIosOrderRequest(ios_order_id=ios_order_id).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=account_response_parser(QueryOrderIdByIosOrderResponse),
        )

    @validate_request
    def query_publish_goods(
        self,
        env: int,
        *,
        pay_sig: Optional[str] = None,
    ) -> AccountResponse[QueryPublishGoodsResponse]:
        """接口英文名：query_publish_goods

        该接口用于查询批量发布道具任务。

        :param env: 0-正式环境 1-沙箱环境。
        :type env: int
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: QueryPublishGoodsResponse 对象，包含 publish_item、status。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[QueryPublishGoodsResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_publish_goods.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_publish_goods.md
        """
        return self._xpay(
            "/xpay/query_publish_goods",
            QueryPublishGoodsRequest(env=env).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=account_response_parser(QueryPublishGoodsResponse),
        )

    @validate_request
    def query_punishment_reasons(
        self,
        *,
        pay_sig: Optional[str] = None,
    ) -> AccountResponse[QueryPunishmentReasonsResponse]:
        """接口英文名：query_punishment_reasons

        该接口用于商户被管控原因查询。

        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: QueryPunishmentReasonsResponse 对象，包含 nickname、merchant_code、limited_functions、other_limited_functions 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[QueryPunishmentReasonsResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_punishment_reasons.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_punishment_reasons.md
        """
        return self._xpay(
            "/xpay/query_punishment_reasons",
            EmptyRequest().to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=account_response_parser(QueryPunishmentReasonsResponse),
        )

    @validate_request
    def query_recover_bill(
        self, page: int, page_size: int, filter: JSON, env: int
    ) -> AccountResponse[QueryRecoverBillResponse]:
        """接口英文名：query_recover_bill

        该接口用于查询广告金回收记录。

        :param page: 查询页码，不小于 1。
        :type page: int
        :param page_size: 每页记录数量。
        :type page_size: int
        :param filter: 查询过滤条件。

            - recover_time_begin（数值，查询回收开始时间，unix秒级时间戳）
            - recover_time_end（数值，查询回收结束时间，unix秒级时间戳）
            - bill_id（str，(可选)广告金回收单 ID）

        :type filter: JSON
        :param env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        :type env: int
        :returns: QueryRecoverBillResponse 对象，包含 bill_list、total_page。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[QueryRecoverBillResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_recover_bill.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_recover_bill.md
        """
        return self._request(
            "POST",
            "/xpay/query_recover_bill",
            json=QueryRecoverBillRequest(
                page=page, page_size=page_size, filter=filter, env=env
            ).to_payload(),
            result_processor=account_response_parser(QueryRecoverBillResponse),
        )

    @validate_request
    def query_subscribe_contract(
        self,
        openid: str,
        product_id: str,
        out_contract_code: str,
        *,
        pay_sig: Optional[str] = None,
    ) -> AccountResponse[QuerySubscribeContractResponse]:
        """接口英文名：query_subscribe_contract

        该接口用于查询签约关系。

        :param openid: 用户的openid。
        :type openid: str
        :param product_id: 道具 id，需为订阅制道具。
        :type product_id: str
        :param out_contract_code: 签约时传入的协议号。
        :type out_contract_code: str
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: QuerySubscribeContractResponse 对象中的 authorization_state 表示SIGNED: 签约生效中。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[QuerySubscribeContractResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_subscribe_contract.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_subscribe_contract.md
        """
        return self._xpay(
            "/xpay/query_subscribe_contract",
            QuerySubscribeContractRequest(
                openid=openid,
                product_id=product_id,
                out_contract_code=out_contract_code,
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=account_response_parser(QuerySubscribeContractResponse),
        )

    @validate_request
    def query_transfer_account(
        self, env: int
    ) -> AccountResponse[QueryTransferAccountResponse]:
        """接口英文名：query_transfer_account

        该接口用于查询广告金充值账户。

        :param env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        :type env: int
        :returns: QueryTransferAccountResponse 对象中的 acct_list 表示广告金充值账户列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[QueryTransferAccountResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_transfer_account.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_transfer_account.md
        """
        return self._request(
            "POST",
            "/xpay/query_transfer_account",
            json=QueryTransferAccountRequest(env=env).to_payload(),
            result_processor=account_response_parser(QueryTransferAccountResponse),
        )

    @validate_request
    def query_upload_goods(
        self,
        env: int,
        *,
        pay_sig: Optional[str] = None,
    ) -> AccountResponse[QueryUploadGoodsResponse]:
        """接口英文名：query_upload_goods

        该接口用于查询批量上传道具任务。

        :param env: 0-正式环境 1-沙箱环境。
        :type env: int
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: QueryUploadGoodsResponse 对象，包含 upload_item、status。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[QueryUploadGoodsResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_upload_goods.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_upload_goods.md
        """
        return self._xpay(
            "/xpay/query_upload_goods",
            QueryUploadGoodsRequest(env=env).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=account_response_parser(QueryUploadGoodsResponse),
        )

    @validate_request
    def query_user_balance(
        self,
        openid: str,
        env: int,
        user_ip: str,
        *,
        signature: Optional[str] = None,
        pay_sig: Optional[str] = None,
        session_key: Optional[str] = None,
    ) -> AccountResponse[QueryUserBalanceResponse]:
        """接口英文名：query_user_balance

        该接口用于查询代币余额。

        :param openid: 用户的openid。
        :type openid: str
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
        :returns: QueryUserBalanceResponse 对象，包含 balance、present_balance、sum_save、sum_present 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[QueryUserBalanceResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_user_balance.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_user_balance.md
        """
        return self._xpay(
            "/xpay/query_user_balance",
            QueryUserBalanceRequest(
                openid=openid, env=env, user_ip=user_ip
            ).to_payload(),
            parse_query(
                UserPaymentSignatureParams, {"signature": signature, "pay_sig": pay_sig}
            ),
            session_key=session_key,
            user_signature=True,
            result_processor=account_response_parser(QueryUserBalanceResponse),
        )

    @validate_request
    def query_withdraw_order(
        self,
        withdraw_no: str,
        env: int,
        *,
        pay_sig: Optional[str] = None,
    ) -> AccountResponse[QueryWithdrawOrderResponse]:
        """接口英文名：query_withdraw_order

        该接口用于查询提现单。

        :param withdraw_no: 提现单单号。
        :type withdraw_no: str
        :param env: 0-正式环境 1-沙箱环境。
        :type env: int
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: QueryWithdrawOrderResponse 对象，包含 withdraw_no、status、withdraw_amount、wx_withdraw_no 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[QueryWithdrawOrderResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_withdraw_order.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_withdraw_order.md
        """
        return self._xpay(
            "/xpay/query_withdraw_order",
            QueryWithdrawOrderRequest(withdraw_no=withdraw_no, env=env).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=account_response_parser(QueryWithdrawOrderResponse),
        )

    @validate_request
    def refund_order(
        self,
        openid: str,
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
    ) -> AccountResponse[RefundOrderResponse]:
        """接口英文名：refund_order

        该接口用于启动订单退款任务。

        :param openid: 下单时的用户openid。
        :type openid: str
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
        :returns: RefundOrderResponse 对象，包含 refund_order_id、refund_wx_order_id、pay_order_id、pay_wx_order_id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[RefundOrderResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_refund_order.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_refund_order.md
        """
        return self._xpay(
            "/xpay/refund_order",
            RefundOrderRequest(
                openid=openid,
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
            result_processor=account_response_parser(RefundOrderResponse),
        )

    @validate_request
    def response_complaint(
        self,
        env: int,
        complaint_id: str,
        response_content: str,
        response_images: List[Any],
        *,
        pay_sig: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：response_complaint

        该接口用于回复用户。

        :param env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        :type env: int
        :param complaint_id: 投诉id，get_complaint_list接口返回。
        :type complaint_id: str
        :param response_content: 回复内容。
        :type response_content: str
        :param response_images: 每一项的内容为string，传upload_vp_file接口返回的file_id。
        :type response_images: List[Any]
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_response_complaint.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_response_complaint.md
        """
        return self._xpay(
            "/xpay/response_complaint",
            ResponseComplaintRequest(
                env=env,
                complaint_id=complaint_id,
                response_content=response_content,
                response_images=response_images,
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def send_subscribe_pre_payment(
        self,
        openid: str,
        deduct_price: int,
        product_id: str,
        out_contract_code: str,
        *,
        pay_sig: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：send_subscribe_pre_payment

        该接口用于预通知扣款。

        :param openid: 用户的openid。
        :type openid: str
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
        return self._xpay(
            "/xpay/send_subscribe_pre_payment",
            SendSubscribePrePaymentRequest(
                openid=openid,
                deduct_price=deduct_price,
                product_id=product_id,
                out_contract_code=out_contract_code,
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def start_download_order(
        self,
        begin_ds: int,
        end_ds: int,
        order_type: int,
        env: int,
        pay_channel: int,
        *,
        pay_sig: Optional[str] = None,
        order_info: Optional[str] = None,
        is_provided: Optional[bool] = None,
        refund_status: Optional[int] = None,
    ) -> AccountResponse[StartDownLoadOrderResponse]:
        """接口英文名：start_download_order

        该接口用于下载支付订单。

        :param begin_ds: 开始日期，格式 YYYYMMDD。
        :type begin_ds: int
        :param end_ds: 结束日期，格式 YYYYMMDD，与 begin_ds 间隔不超过 31 天。
        :type end_ds: int
        :param order_type: 订单类型：1=代币交易订单 /2=道具直购交易订单 /3=会员订阅订单 /4=退款订单。
        :type order_type: int
        :param env: 环境标识：0=现网 /1=沙箱（用于基类签名校验）。
        :type env: int
        :param pay_channel: 支付渠道：1=普通虚拟支付 /2=苹果IAP。
        :type pay_channel: int
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :param order_info: 订单信息搜索关键字，支持按交易单号/商户单号/用户ID 模糊匹配。
        :type order_info: Optional[str]
        :param is_provided: 发货状态，order_type 为 2(道具) 或 3(会员订阅) 时必须传入。
        :type is_provided: Optional[bool]
        :param refund_status: 退款状态筛选，仅 order_type=4(退款订单) 时有效；0=全部 /2=已退款 /4=退款中 /5=退款失败；不传默认 0（全部）。
        :type refund_status: Optional[int]
        :returns: StartDownLoadOrderResponse 对象中的 task_id 表示下载任务 ID，用于后续查询下载结果。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[StartDownLoadOrderResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_start_download_order.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_start_download_order.md
        """
        return self._xpay(
            "/xpay/start_download_order",
            StartDownLoadOrderRequest(
                begin_ds=begin_ds,
                end_ds=end_ds,
                order_type=order_type,
                order_info=order_info,
                is_provided=is_provided,
                refund_status=refund_status,
                env=env,
                pay_channel=pay_channel,
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=account_response_parser(StartDownLoadOrderResponse),
        )

    @validate_request
    def start_publish_goods(
        self,
        publish_item: List[JSON],
        env: int,
        *,
        pay_sig: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：start_publish_goods

        该接口用于启动批量发布道具任务。

        :param publish_item: 发布的商品列表。
            每个元素使用以下字段。

            - id（str，道具id，添加到开发环境时传的道具id）

        :type publish_item: List[JSON]
        :param env: 0-正式环境 1-沙箱环境。
        :type env: int
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_start_publish_goods.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_start_publish_goods.md
        """
        return self._xpay(
            "/xpay/start_publish_goods",
            StartPublishGoodsRequest(publish_item=publish_item, env=env).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def start_upload_goods(
        self,
        upload_item: List[JSON],
        env: int,
        *,
        pay_sig: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：start_upload_goods

        该接口用于批量上传道具。

        :param upload_item: 上传的商品列表。
            每个元素使用以下字段。

            - id（str）
            - name（str）
            - price（数值，道具单价，单位分，需要大于0）
            - remark（str）
            - item_url（str，道具图片的url地址，当前仅支持jpg,png等格式）

        :type upload_item: List[JSON]
        :param env: 0-正式环境 1-沙箱环境。
        :type env: int
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_start_upload_goods.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_start_upload_goods.md
        """
        return self._xpay(
            "/xpay/start_upload_goods",
            StartUploadGoodsRequest(upload_item=upload_item, env=env).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def submit_subscribe_pay_order(
        self,
        openid: str,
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

        :param openid: 用户的openid。
        :type openid: str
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
        return self._xpay(
            "/xpay/submit_subscribe_pay_order",
            SubmitSubscribePayOrderRequest(
                openid=openid,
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

    @validate_request
    def upload_vp_file(
        self,
        env: int,
        base64_img: str,
        img_url: str,
        file_name: str,
        *,
        pay_sig: Optional[str] = None,
    ) -> AccountResponse[UploadVpFileResponse]:
        """接口英文名：upload_vp_file

        该接口用于上传媒体文件。

        :param env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        :type env: int
        :param base64_img: 经base64编码后的图片内容，使用这个字段最多只能传1m的图片，超过1m请使用img_url字段。
        :type base64_img: str
        :param img_url: 图片url，需要能直接下载，不能是返回302等返回码的地址，最高允许传2m图片（优先使用img_url）。
        :type img_url: str
        :param file_name: 图片名称。
        :type file_name: str
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: UploadVpFileResponse 对象中的 file_id 表示返回文件id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[UploadVpFileResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_upload_vp_file.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_upload_vp_file.md
        """
        return self._xpay(
            "/xpay/upload_vp_file",
            UploadVpFileRequest(
                env=env, base64_img=base64_img, img_url=img_url, file_name=file_name
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=account_response_parser(UploadVpFileResponse),
        )
