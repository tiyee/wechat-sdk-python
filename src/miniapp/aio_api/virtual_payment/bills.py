# Generated from src/miniapp/api/virtual_payment/bills.py by tools/generate_aio_api.py.
"""小程序虚拟支付账单接口."""

from typing import Optional

from ....core.request import (
    JSON,
    parse_query,
    renamed_keywords,
    validate_request,
)
from ....core.responses import response_parser
from ...models.virtual_payment.bills import (
    CreateFundsBillRequest,
    CreateFundsBillResponse,
    DownloadAdverFundsOrderRequest,
    DownloadAdverFundsOrderResponse,
    DownloadBillRequest,
    DownloadBillResponse,
    DownloadIosSettlementBillRequest,
    DownloadIosSettlementBillResponse,
    QueryAdverFundsRequest,
    QueryAdverFundsResponse,
    QueryDownloadOrderRequest,
    QueryDownloadOrderResponse,
    QueryFundsBillRequest,
    QueryFundsBillResponse,
    QueryRecoverBillRequest,
    QueryRecoverBillResponse,
    StartDownloadOrderRequest,
    StartDownloadOrderResponse,
)
from ...models.virtual_payment.signatures import (
    PaymentSignatureParams,
)
from ._base import VirtualPaymentGroupAPI


class BillsAPI(VirtualPaymentGroupAPI):
    """小程序虚拟支付账单接口."""

    @validate_request
    async def create_funds_bill(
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
    ) -> CreateFundsBillResponse:
        """接口英文名：create_funds_bill.

        该接口用于充值广告金。

        Args:
            transfer_amount (int): 充值金额，单位分。
            transfer_account_uid (int): 充值账户 uid。
            transfer_account_name (str): 充值账户名称。
            transfer_account_agency_id (int): 充值账户服务商账号 id。
            request_id (str): 用户定义每一次请求的唯一 id，相同 id 的不同请求视为重复请求(不超过 1024 个字符)。
            settle_begin (int): 充值所使用的广告金对应的结算周期开始时间，unix秒级时间戳。
            settle_end (int): 充值所使用的广告金对应的结算周期结束时间，unix秒级时间戳。
            env (int): 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
            authorize_advertise (int): 是否授权广告数据, 0:否，1:是。
            fund_type (int): 广告金发放原因， 0:通用赠送，1:广告激励，2:定向激励。

        Returns:
            CreateFundsBillResponse: bill_id 表示充值单 id。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_create_funds_bill.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_create_funds_bill.md
        """
        return await self._arequest(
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
            result_processor=response_parser(CreateFundsBillResponse),
        )

    @validate_request
    async def download_adver_funds_order(
        self, fund_id: str, env: int
    ) -> DownloadAdverFundsOrderResponse:
        """接口英文名：download_adverfunds_order.

        该接口用于下载广告金对应的商户订单信息。

        Args:
            fund_id (str): 广告金发放ID。
            env (int): 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。

        Returns:
            DownloadAdverFundsOrderResponse: url 表示订单下载链接。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_download_adverfunds_order.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_download_adverfunds_order.md
        """
        return await self._arequest(
            "POST",
            "/xpay/download_adverfunds_order",
            json=DownloadAdverFundsOrderRequest(fund_id=fund_id, env=env).to_payload(),
            result_processor=self._with_download_urls(
                response_parser(DownloadAdverFundsOrderResponse), "url"
            ),
        )

    @validate_request
    async def download_bill(
        self,
        begin_ds: int,
        end_ds: int,
        *,
        pay_sig: Optional[str] = None,
    ) -> DownloadBillResponse:
        """接口英文名：download_bill.

        该接口用于下载小程序账单。

        Args:
            begin_ds (int): 起始时间（如20230801）。
            end_ds (int): 截止时间（如20230810）。
            pay_sig (Optional[str]): 支付签名。

        Returns:
            DownloadBillResponse: url 表示下载地址（有效时间为半小时，失效后需重新获取）。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_download_bill.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_download_bill.md
        """
        return await self._xpay(
            "/xpay/download_bill",
            DownloadBillRequest(begin_ds=begin_ds, end_ds=end_ds).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=self._with_download_urls(
                response_parser(DownloadBillResponse), "url"
            ),
        )

    @validate_request
    async def download_ios_settlement_bill(
        self,
        start_month: str,
        end_month: str,
        *,
        pay_sig: Optional[str] = None,
    ) -> DownloadIosSettlementBillResponse:
        """接口英文名：download_ios_settlement_bill.

        该接口用于下载虚拟支付ios月结账单。

        Args:
            start_month (str): 开始月份，格式 YYYYMM。
            end_month (str): 结束月份，格式 YYYYMM。
            pay_sig (Optional[str]): 支付签名。

        Returns:
            DownloadIosSettlementBillResponse: bill_list 表示结算单列表。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_download_ios_settlement_bill.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_download_ios_settlement_bill.md
        """
        return await self._xpay(
            "/xpay/download_ios_settlement_bill",
            DownloadIosSettlementBillRequest(
                start_month=start_month, end_month=end_month
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=self._with_download_urls(
                response_parser(DownloadIosSettlementBillResponse),
                "bill_list.bill_url",
            ),
        )

    @renamed_keywords(filter="filter_criteria")
    @validate_request
    async def query_adver_funds(
        self,
        *,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        filter_criteria: Optional[JSON] = None,
        env: Optional[int] = None,
    ) -> QueryAdverFundsResponse:
        """接口英文名：query_adver_funds.

        该接口用于查询广告金发放记录。

        Args:
            page (Optional[int]): 查询页码，不小于 1。
            page_size (Optional[int]): 每页记录数量。
            filter_criteria (Optional[JSON]): 查询过滤条件。

                - settle_begin（数值，查询结算周期开始时间，unix秒级时间戳）
                - settle_end（数值，查询结算周期结束时间，unix秒级时间戳）
                - fund_type（数值，(可选)广告金发放原因， 0:通用赠送，1:广告激励，2:定向激励）
            env (Optional[int]): 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。

        Returns:
            QueryAdverFundsResponse: 包含 adver_funds_list、total_page。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_adver_funds.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_adver_funds.md
        """
        return await self._arequest(
            "POST",
            "/xpay/query_adver_funds",
            json=QueryAdverFundsRequest(
                page=page, page_size=page_size, filter=filter_criteria, env=env
            ).to_payload(),
            result_processor=response_parser(QueryAdverFundsResponse),
        )

    @validate_request
    async def query_download_order(
        self,
        task_id: str,
        env: int,
        *,
        pay_sig: Optional[str] = None,
    ) -> QueryDownloadOrderResponse:
        """接口英文名：query_download_order.

        该接口用于查询下载订单任务。

        Args:
            task_id (str): 下载任务 ID，由 StartDownloadOrder 接口返回。
            env (int): 环境标识：0=现网 /1=沙箱（用于基类签名校验）。
            pay_sig (Optional[str]): 支付签名。

        Returns:
            QueryDownloadOrderResponse: 包含 task_id、status、download_url、expire_at。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_download_order.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_download_order.md
        """
        return await self._xpay(
            "/xpay/query_download_order",
            QueryDownloadOrderRequest(task_id=task_id, env=env).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=self._with_download_urls(
                response_parser(QueryDownloadOrderResponse), "download_url"
            ),
        )

    @renamed_keywords(filter="filter_criteria")
    @validate_request
    async def query_funds_bill(
        self, page: int, page_size: int, filter_criteria: JSON, env: int
    ) -> QueryFundsBillResponse:
        """接口英文名：query_funds_bill.

        该接口用于查询广告金充值记录。

        Args:
            page (int): 查询页码，不小于 1。
            page_size (int): 每页记录数量。
            filter_criteria (JSON): 查询过滤条件。

                - oper_time_begin（数值，查询充值开始时间，unix秒级时间戳）
                - oper_time_end（数值，查询充值结束时间，unix秒级时间戳）
                - bill_id（str，(可选)广告金充值单 ID）
                - request_id（str）
            env (int): 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。

        Returns:
            QueryFundsBillResponse: 包含 bill_list、total_page。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_funds_bill.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_funds_bill.md
        """
        return await self._arequest(
            "POST",
            "/xpay/query_funds_bill",
            json=QueryFundsBillRequest(
                page=page, page_size=page_size, filter=filter_criteria, env=env
            ).to_payload(),
            result_processor=response_parser(QueryFundsBillResponse),
        )

    @renamed_keywords(filter="filter_criteria")
    @validate_request
    async def query_recover_bill(
        self, page: int, page_size: int, filter_criteria: JSON, env: int
    ) -> QueryRecoverBillResponse:
        """接口英文名：query_recover_bill.

        该接口用于查询广告金回收记录。

        Args:
            page (int): 查询页码，不小于 1。
            page_size (int): 每页记录数量。
            filter_criteria (JSON): 查询过滤条件。

                - recover_time_begin（数值，查询回收开始时间，unix秒级时间戳）
                - recover_time_end（数值，查询回收结束时间，unix秒级时间戳）
                - bill_id（str，(可选)广告金回收单 ID）
            env (int): 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。

        Returns:
            QueryRecoverBillResponse: 包含 bill_list、total_page。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_recover_bill.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_recover_bill.md
        """
        return await self._arequest(
            "POST",
            "/xpay/query_recover_bill",
            json=QueryRecoverBillRequest(
                page=page, page_size=page_size, filter=filter_criteria, env=env
            ).to_payload(),
            result_processor=response_parser(QueryRecoverBillResponse),
        )

    @validate_request
    async def start_download_order(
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
    ) -> StartDownloadOrderResponse:
        """接口英文名：start_download_order.

        该接口用于下载支付订单。

        Args:
            begin_ds (int): 开始日期，格式 YYYYMMDD。
            end_ds (int): 结束日期，格式 YYYYMMDD，与 begin_ds 间隔不超过 31 天。
            order_type (int): 订单类型：1=代币交易订单 /2=道具直购交易订单 /3=会员订阅订单 /4=退款订单。
            env (int): 环境标识：0=现网 /1=沙箱（用于基类签名校验）。
            pay_channel (int): 支付渠道：1=普通虚拟支付 /2=苹果IAP。
            pay_sig (Optional[str]): 支付签名。
            order_info (Optional[str]): 订单信息搜索关键字，支持按交易单号/商户单号/用户ID 模糊匹配。
            is_provided (Optional[bool]): 发货状态，order_type 为 2(道具) 或 3(会员订阅) 时必须传入。
            refund_status (Optional[int]): 退款状态筛选，仅 order_type=4(退款订单) 时有效；0=全部 /2=已退款 /4=退款中 /5=退款失败；不传默认 0（全部）。

        Returns:
            StartDownloadOrderResponse: task_id 表示下载任务 ID，用于后续查询下载结果。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_start_download_order.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_start_download_order.md
        """
        return await self._xpay(
            "/xpay/start_download_order",
            StartDownloadOrderRequest(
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
            result_processor=response_parser(StartDownloadOrderResponse),
        )
