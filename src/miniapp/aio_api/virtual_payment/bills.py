# Generated from src/miniapp/api/virtual_payment/bills.py by tools/generate_aio_api.py.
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
        :returns: CreateFundsBillResponse 对象中的 bill_id 表示充值单 id。
        :rtype: CreateFundsBillResponse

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
        """接口英文名：download_adverfunds_order

        该接口用于下载广告金对应的商户订单信息。

        :param fund_id: 广告金发放ID。
        :type fund_id: str
        :param env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        :type env: int
        :returns: DownloadAdverFundsOrderResponse 对象中的 url 表示订单下载链接。
        :rtype: DownloadAdverFundsOrderResponse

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
        """接口英文名：download_bill

        该接口用于下载小程序账单。

        :param begin_ds: 起始时间（如20230801）。
        :type begin_ds: int
        :param end_ds: 截止时间（如20230810）。
        :type end_ds: int
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: DownloadBillResponse 对象中的 url 表示下载地址（有效时间为半小时，失效后需重新获取）。
        :rtype: DownloadBillResponse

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
        """接口英文名：download_ios_settlement_bill

        该接口用于下载虚拟支付ios月结账单。

        :param start_month: 开始月份，格式 YYYYMM。
        :type start_month: str
        :param end_month: 结束月份，格式 YYYYMM。
        :type end_month: str
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: DownloadIosSettlementBillResponse 对象中的 bill_list 表示结算单列表。
        :rtype: DownloadIosSettlementBillResponse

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
        """接口英文名：query_adver_funds

        该接口用于查询广告金发放记录。

        :param page: 查询页码，不小于 1。
        :type page: Optional[int]
        :param page_size: 每页记录数量。
        :type page_size: Optional[int]
        :param filter_criteria: 查询过滤条件。

            - settle_begin（数值，查询结算周期开始时间，unix秒级时间戳）
            - settle_end（数值，查询结算周期结束时间，unix秒级时间戳）
            - fund_type（数值，(可选)广告金发放原因， 0:通用赠送，1:广告激励，2:定向激励）

        :type filter_criteria: Optional[JSON]
        :param env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        :type env: Optional[int]
        :returns: QueryAdverFundsResponse 对象，包含 adver_funds_list、total_page。
        :rtype: QueryAdverFundsResponse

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
        """接口英文名：query_download_order

        该接口用于查询下载订单任务。

        :param task_id: 下载任务 ID，由 StartDownloadOrder 接口返回。
        :type task_id: str
        :param env: 环境标识：0=现网 /1=沙箱（用于基类签名校验）。
        :type env: int
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: QueryDownloadOrderResponse 对象，包含 task_id、status、download_url、expire_at。
        :rtype: QueryDownloadOrderResponse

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
        """接口英文名：query_funds_bill

        该接口用于查询广告金充值记录。

        :param page: 查询页码，不小于 1。
        :type page: int
        :param page_size: 每页记录数量。
        :type page_size: int
        :param filter_criteria: 查询过滤条件。

            - oper_time_begin（数值，查询充值开始时间，unix秒级时间戳）
            - oper_time_end（数值，查询充值结束时间，unix秒级时间戳）
            - bill_id（str，(可选)广告金充值单 ID）
            - request_id（str）

        :type filter_criteria: JSON
        :param env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        :type env: int
        :returns: QueryFundsBillResponse 对象，包含 bill_list、total_page。
        :rtype: QueryFundsBillResponse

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
        """接口英文名：query_recover_bill

        该接口用于查询广告金回收记录。

        :param page: 查询页码，不小于 1。
        :type page: int
        :param page_size: 每页记录数量。
        :type page_size: int
        :param filter_criteria: 查询过滤条件。

            - recover_time_begin（数值，查询回收开始时间，unix秒级时间戳）
            - recover_time_end（数值，查询回收结束时间，unix秒级时间戳）
            - bill_id（str，(可选)广告金回收单 ID）

        :type filter_criteria: JSON
        :param env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        :type env: int
        :returns: QueryRecoverBillResponse 对象，包含 bill_list、total_page。
        :rtype: QueryRecoverBillResponse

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
        :returns: StartDownloadOrderResponse 对象中的 task_id 表示下载任务 ID，用于后续查询下载结果。
        :rtype: StartDownloadOrderResponse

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
