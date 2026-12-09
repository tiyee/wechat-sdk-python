from datetime import datetime
from typing import Optional

from pydantic import Field, model_validator

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
)


class FilterFields(RequestFields, total=False):
    settle_begin: Optional[JSONNumber]
    settle_end: Optional[JSONNumber]
    fund_type: Optional[JSONNumber]


class QueryFundsBillFilterFields(RequestFields, total=False):
    oper_time_begin: Optional[JSONNumber]
    oper_time_end: Optional[JSONNumber]
    bill_id: Optional[str]
    request_id: Optional[str]


class QueryRecoverBillFilterFields(RequestFields, total=False):
    recover_time_begin: Optional[JSONNumber]
    recover_time_end: Optional[JSONNumber]
    bill_id: Optional[str]


class CreateFundsBillResponse(BaseResponse):
    bill_id: Optional[str] = Field(None, description="充值单 id")


class DownloadAdverFundsOrderResponse(BaseResponse):
    url: Optional[str] = Field(None, description="订单下载链接")


class DownloadBillResponse(BaseResponse):
    url: Optional[str] = Field(
        None, description="下载地址（有效时间为半小时，失效后需重新获取）"
    )


class DownloadIosSettlementBillBillList(BaseResponse):
    month: Optional[str] = Field(None, description="月份，格式 YYYYMM")
    bill_url: Optional[str] = Field(
        None, description="账单下载链接，及时使用，一定时间后失效"
    )


class DownloadIosSettlementBillResponse(BaseResponse):
    bill_list: Optional[list[DownloadIosSettlementBillBillList]] = Field(
        None, description="结算单列表"
    )


class QueryAdverFundsAdverFundsList(BaseResponse):
    settle_begin: Optional[int] = Field(
        None, description="结算周期开始时间，unix秒级时间戳"
    )
    settle_end: Optional[int] = Field(
        None, description="结算周期结束时间，unix秒级时间戳"
    )
    total_amount: Optional[int] = Field(None, description="发放广告金金额，单位分")
    remain_amount: Optional[int] = Field(None, description="剩余可用广告金金额，单位分")
    expire_time: Optional[int] = Field(
        None, description="广告金过期时间，unix秒级时间戳"
    )
    fund_type: Optional[int] = Field(
        None, description="广告金发放原因， 0:通用赠送，1:广告激励，2:定向激励"
    )
    fund_id: Optional[str] = Field(None, description="广告金发放ID")


class QueryAdverFundsResponse(BaseResponse):
    adver_funds_list: Optional[list[QueryAdverFundsAdverFundsList]] = Field(
        None, description="广告金发放记录列表"
    )
    total_page: Optional[int] = Field(None, description="查询命中总的页数")


class QueryDownloadOrderResponse(BaseResponse):
    task_id: Optional[str] = Field(None, description="下载任务 ID，与请求参数对应")
    status: Optional[int] = Field(
        None, description="任务状态：0=初始化 /1=运行中 /2=成功 /3=失败"
    )
    download_url: Optional[str] = Field(
        None, description="下载文件 URL，仅 status=2(成功) 时有值"
    )
    expire_at: Optional[int] = Field(
        None, description="URL 过期时间（Unix 秒级时间戳）"
    )


class QueryFundsBillBillList(BaseResponse):
    bill_id: Optional[str] = Field(None, description="充值单 ID")
    oper_time: Optional[int] = Field(None, description="充值时间，unix秒级时间戳")
    settle_begin: Optional[int] = Field(
        None, description="对应广告金结算周期开始时间，unix秒级时间戳"
    )
    settle_end: Optional[int] = Field(
        None, description="对应广告金结算周期结束时间，unix秒级时间戳"
    )
    fund_id: Optional[str] = Field(None, description="对应广告金ID")
    transfer_account_name: Optional[str] = Field(None, description="充值账户")
    transfer_account_uid: Optional[JSONNumber] = Field(None, description="充值账户UID")
    transfer_amount: Optional[int] = Field(None, description="充值金额，单位：分")
    status: Optional[int] = Field(
        None, description="广告金充值状态：0-充值中，1-充值成功，2-充值失败"
    )
    request_id: Optional[str] = Field(
        None,
        description="调用接口 create_funds_bill 进行广告金充值时传入的 request_id 字段",
    )


class QueryFundsBillResponse(BaseResponse):
    bill_list: Optional[list[QueryFundsBillBillList]] = Field(
        None, description="广告金充值记录列表"
    )
    total_page: Optional[int] = Field(None, description="查询命中总的页数")


class QueryRecoverBillBillList(BaseResponse):
    bill_id: Optional[str] = Field(None, description="回收单 ID")
    recover_time: Optional[int] = Field(None, description="回收时间，unix秒级时间戳")
    settle_begin: Optional[int] = Field(
        None, description="结算周期开始时间，unix秒级时间戳"
    )
    settle_end: Optional[int] = Field(
        None, description="结算周期结束时间，unix秒级时间戳"
    )
    fund_id: Optional[str] = Field(None, description="对应的发放广告金ID")
    recover_account_name: Optional[str] = Field(None, description="回收广告金账户")
    recover_amount: Optional[int] = Field(None, description="回收金额，单位：分")
    refund_order_list: Optional[list[JSONValue]] = Field(
        None, description="对应的退款订单 id"
    )


class QueryRecoverBillResponse(BaseResponse):
    bill_list: Optional[list[QueryRecoverBillBillList]] = Field(
        None, description="广告金回收记录列表"
    )
    total_page: Optional[int] = Field(None, description="查询命中总的页数")


class StartDownloadOrderResponse(BaseResponse):
    task_id: Optional[str] = Field(
        None, description="下载任务 ID，用于后续查询下载结果"
    )


class CreateFundsBillRequest(BaseRequest):
    transfer_amount: int = Field(description="充值金额，单位分。")
    transfer_account_uid: int = Field(description="充值账户 uid。")
    transfer_account_name: str = Field(description="充值账户名称。")
    transfer_account_agency_id: int = Field(description="充值账户服务商账号 id。")
    request_id: str = Field(
        max_length=1024,
        description="用户定义每一次请求的唯一 id，相同 id 的不同请求视为重复请求(不超过 1024 个字符)。",
    )
    settle_begin: int = Field(
        description="充值所使用的广告金对应的结算周期开始时间，unix秒级时间戳。"
    )
    settle_end: int = Field(
        description="充值所使用的广告金对应的结算周期结束时间，unix秒级时间戳。"
    )
    env: int = Field(
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。"
    )
    authorize_advertise: int = Field(description="是否授权广告数据, 0:否，1:是。")
    fund_type: int = Field(
        description="广告金发放原因， 0:通用赠送，1:广告激励，2:定向激励。"
    )


class DownloadAdverFundsOrderRequest(BaseRequest):
    fund_id: str = Field(description="广告金发放ID。")
    env: int = Field(
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。"
    )


class DownloadBillRequest(BaseRequest):
    begin_ds: int = Field(description="起始时间（如20230801）。")
    end_ds: int = Field(description="截止时间（如20230810）。")


class DownloadIosSettlementBillRequest(BaseRequest):
    start_month: str = Field(description="开始月份，格式 YYYYMM。")
    end_month: str = Field(description="结束月份，格式 YYYYMM。")


class QueryAdverFundsRequest(BaseRequest):
    page: Optional[int] = Field(None, ge=1, description="查询页码，不小于 1。")
    page_size: Optional[int] = Field(None, description="每页记录数量。")
    filter: Optional[RequestObject[FilterFields]] = Field(
        None, description="查询过滤条件。"
    )
    env: Optional[int] = Field(
        None,
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。",
    )


class QueryDownloadOrderRequest(BaseRequest):
    task_id: str = Field(description="下载任务 ID，由 StartDownloadOrder 接口返回。")
    env: int = Field(description="环境标识：0=现网 /1=沙箱（用于基类签名校验）。")


class QueryFundsBillRequest(BaseRequest):
    page: int = Field(ge=1, description="查询页码，不小于 1。")
    page_size: int = Field(description="每页记录数量。")
    filter: RequestObject[QueryFundsBillFilterFields] = Field(
        description="查询过滤条件。"
    )
    env: int = Field(
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。"
    )


class QueryRecoverBillRequest(BaseRequest):
    page: int = Field(ge=1, description="查询页码，不小于 1。")
    page_size: int = Field(description="每页记录数量。")
    filter: RequestObject[QueryRecoverBillFilterFields] = Field(
        description="查询过滤条件。"
    )
    env: int = Field(
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。"
    )


class StartDownloadOrderRequest(BaseRequest):
    begin_ds: int = Field(description="开始日期，格式 YYYYMMDD。")
    end_ds: int = Field(
        description="结束日期，格式 YYYYMMDD，与 begin_ds 间隔不超过 31 天。"
    )
    order_type: int = Field(
        description="订单类型：1=代币交易订单 /2=道具直购交易订单 /3=会员订阅订单 /4=退款订单。"
    )
    order_info: Optional[str] = Field(
        None,
        description="订单信息搜索关键字，支持按交易单号/商户单号/用户ID 模糊匹配。",
    )
    is_provided: Optional[bool] = Field(
        None, description="发货状态，order_type 为 2(道具) 或 3(会员订阅) 时必须传入。"
    )
    refund_status: Optional[int] = Field(
        None,
        description="退款状态筛选，仅 order_type=4(退款订单) 时有效；0=全部 /2=已退款 /4=退款中 /5=退款失败；不传默认 0（全部）。",
    )
    env: int = Field(description="环境标识：0=现网 /1=沙箱（用于基类签名校验）。")
    pay_channel: int = Field(description="支付渠道：1=普通虚拟支付 /2=苹果IAP。")

    @model_validator(mode="after")
    def default_refund_status(self):
        if self.refund_status is None and self.order_type == 4:
            self.refund_status = 0
        return self

    @model_validator(mode="after")
    def check_bill_dates(self):
        begin = datetime.strptime(str(self.begin_ds), "%Y%m%d")
        end = datetime.strptime(str(self.end_ds), "%Y%m%d")
        if not 0 <= (end - begin).days <= 31:
            raise ValueError("开始日期与结束日期的间隔须在 31 天以内")
        return self
