from datetime import datetime
from typing import List, Optional, Union

from pydantic import Field, field_validator, model_validator

from wechat_sdk.core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONObject,
    JSONValue,
)
from wechat_sdk.core.models import StatusResponse as StatusResponse


class UserPaymentSignatureParams(BaseRequest):
    signature: Optional[str] = Field(None, description="用户态签名")
    pay_sig: Optional[str] = Field(None, description="支付签名")


class PaymentSignatureParams(BaseRequest):
    pay_sig: Optional[str] = Field(None, description="支付签名")


class CancelCurrencyPayResponse(BaseResponse):
    order_id: Optional[str] = Field(None, description="退款订单号")


class CreateFundsBillResponse(BaseResponse):
    bill_id: Optional[str] = Field(None, description="充值单 id")


class CreateWithdrawOrderResponse(BaseResponse):
    withdraw_no: Optional[str] = Field(None, description="提现单号")
    wx_withdraw_no: Optional[str] = Field(None, description="提现单的微信侧单号")


class CurrencyPayResponse(BaseResponse):
    order_id: Optional[str] = Field(None, description="订单号")
    balance: Optional[JSONNumber] = Field(
        None, description="总余额，包括有价和赠送部分"
    )
    used_present_amount: Optional[int] = Field(
        None, description="使用赠送部分的代币数量"
    )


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


class GetComplaintDetailComplaint(BaseResponse):
    complaint_id: Optional[str] = Field(None, description="投诉id")
    complaint_time: Optional[str] = Field(
        None,
        description="投诉时间 格式为yyyy-mm-dd'T'HH:MM:ssXXX，其中XXX为时区偏移，例如：2023-11-28T11:11:49+08:00",
    )
    complaint_detail: Optional[str] = Field(None, description="投诉内容")
    complaint_state: Optional[str] = Field(None, description="投诉状态 PENDING-待处理")
    payer_phone: Optional[str] = Field(None, description="投诉人联系方式")
    payer_open_id: Optional[str] = Field(
        None, alias="payer_openid", description="投诉人在商户AppID下的唯一标识"
    )
    complaint_order_info: Optional[list[JSONValue]] = Field(
        None, description="投诉单关联订单信息"
    )
    complaint_full_refunded: Optional[bool] = Field(
        None, description="投诉单下所有订单是否已全部全额退款"
    )
    incoming_user_response: Optional[bool] = Field(
        None, description="投诉单是否有待回复的用户留言"
    )
    user_complaint_times: Optional[int] = Field(None, description="用户投诉次数")
    complaint_media_list: Optional[list[JSONValue]] = Field(
        None, description="用户上传的投诉相关资料，包括图片凭证等"
    )
    problem_description: Optional[str] = Field(
        None, description="用户发起投诉前选择的faq标题"
    )
    problem_type: Optional[str] = Field(
        None, description="问题类型为申请退款的单据是需要最高优先处理的单据"
    )
    apply_refund_amount: Optional[int] = Field(
        None, description="当问题类型为申请退款时, 有值, (单位:分)"
    )
    user_tag_list: Optional[list[JSONValue]] = Field(
        None, description="用户标签列表，每一项内容为string"
    )
    service_order_info: Optional[list[JSONValue]] = Field(
        None, description="投诉单关联服务单信息"
    )


class GetComplaintDetailResponse(BaseResponse):
    complaint: Optional[GetComplaintDetailComplaint] = Field(
        None, description="与get_complaint_list接口的complaints一致"
    )


class GetComplaintListComplaintsComplaintOrderInfo(BaseResponse):
    transaction_id: Optional[str] = Field(
        None, description="投诉单关联的微信支付交易单号"
    )
    out_trade_no: Optional[str] = Field(
        None, description="渠道单号，query_order接口返回的channel_order_id"
    )
    amount: Optional[JSONNumber] = Field(None, description="订单金额，单位（分）")
    wxa_out_trade_no: Optional[str] = Field(
        None, description="商户单号，商家在拉起支付时传的单号"
    )
    wx_order_id: Optional[str] = Field(None, description="小程序侧单号")


class GetComplaintListComplaintsComplaintMediaList(BaseResponse):
    media_type: Optional[str] = Field(
        None,
        description="媒体文件对应的业务类型，USER_COMPLAINT_IMAGE: 用户提交投诉时上传的图片凭证",
    )
    media_url: Optional[list[JSONValue]] = Field(
        None, description="每一项的内容为string，媒体文件请求url"
    )


class GetComplaintListComplaintsServiceOrderInfo(BaseResponse):
    order_id: Optional[str] = Field(
        None,
        description="微信支付服务订单号，每个微信支付服务订单号与商户号下对应的商户服务订单号一一对应",
    )
    out_order_no: Optional[str] = Field(
        None, description="商户系统内部服务订单号（不是交易单号），与创建订单时一致"
    )
    state: Optional[str] = Field(
        None, description="此处上传的是用户发起投诉时的服务单状态，不会实时更新"
    )


class GetComplaintListComplaints(BaseResponse):
    complaint_id: Optional[str] = Field(None, description="投诉id")
    complaint_time: Optional[str] = Field(
        None,
        description="投诉时间 格式为yyyy-mm-dd'T'HH:MM:ssXXX，其中XXX为时区偏移，例如：2023-11-28T11:11:49+08:00",
    )
    complaint_detail: Optional[str] = Field(None, description="投诉内容")
    complaint_state: Optional[str] = Field(None, description="投诉状态 PENDING-待处理")
    payer_phone: Optional[str] = Field(None, description="投诉人联系方式")
    payer_open_id: Optional[str] = Field(
        None, alias="payer_openid", description="投诉人在商户AppID下的唯一标识"
    )
    complaint_order_info: Optional[
        list[GetComplaintListComplaintsComplaintOrderInfo]
    ] = Field(None, description="投诉单关联订单信息")
    complaint_full_refunded: Optional[bool] = Field(
        None, description="投诉单下所有订单是否已全部全额退款"
    )
    incoming_user_response: Optional[bool] = Field(
        None, description="投诉单是否有待回复的用户留言"
    )
    user_complaint_times: Optional[int] = Field(None, description="用户投诉次数")
    complaint_media_list: Optional[
        list[GetComplaintListComplaintsComplaintMediaList]
    ] = Field(None, description="用户上传的投诉相关资料，包括图片凭证等")
    problem_description: Optional[str] = Field(
        None, description="用户发起投诉前选择的faq标题"
    )
    problem_type: Optional[str] = Field(
        None, description="问题类型为申请退款的单据是需要最高优先处理的单据"
    )
    apply_refund_amount: Optional[int] = Field(
        None, description="当问题类型为申请退款时, 有值, (单位:分)"
    )
    user_tag_list: Optional[list[JSONValue]] = Field(
        None, description="用户标签列表，每一项内容为string"
    )
    service_order_info: Optional[list[GetComplaintListComplaintsServiceOrderInfo]] = (
        Field(None, description="投诉单关联服务单信息")
    )


class GetComplaintListResponse(BaseResponse):
    total: Optional[int] = Field(None, ge=0, description="总条数")
    complaints: Optional[list[GetComplaintListComplaints]] = Field(
        None, description="投诉列表"
    )


class GetNegotiationHistoryHistory(BaseResponse):
    log_id: Optional[str] = Field(None, description="操作流水号")
    operator: Optional[str] = Field(None, description="当前投诉协商记录的操作人")
    operate_time: Optional[str] = Field(
        None,
        description="当前操作时间，格式为yyyy-mm-dd'T'HH:MM:ssXXX，其中XXX为时区偏移，例如：2023-11-28T11:11:49+08:00",
    )
    operate_type: Optional[str] = Field(None, description="当前投诉协商记录的操作类型")
    operate_details: Optional[str] = Field(
        None, description="当前投诉协商记录的具体内容"
    )
    complaint_media_list: Optional[
        list[GetComplaintListComplaintsComplaintMediaList]
    ] = Field(
        None,
        description="投诉单执行操作时上传的资料凭证，包含用户、商户、微信支付客服等角色操作",
    )


class GetNegotiationHistoryResponse(BaseResponse):
    total: Optional[int] = Field(None, ge=0, description="总条数")
    history: Optional[list[GetNegotiationHistoryHistory]] = Field(
        None, description="协商历史"
    )


class GetUploadFileSignResponse(BaseResponse):
    sign: Optional[str] = Field(
        None,
        description="返回微信支付图片请求的Authorization头部值，具体使用方法可查看备注",
    )
    cos_url: Optional[str] = Field(
        None,
        description="当convert_cos为true时才有意义，返回转存后的url地址，30分钟有效",
    )


class PresentCurrencyResponse(BaseResponse):
    balance: Optional[JSONNumber] = Field(None, description="赠送后用户的代币余额")
    order_id: Optional[str] = Field(None, description="赠送单号")
    present_balance: Optional[JSONNumber] = Field(
        None, description="用户收到的总赠送金额"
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


class QueryBizBalanceBalanceAvailable(BaseResponse):
    amount: Optional[str] = Field(None, description="可提现余额，单位元")
    currency_code: Optional[str] = Field(None, description="币种（一般为CNY）")


class QueryBizBalanceResponse(BaseResponse):
    balance_available: Optional[QueryBizBalanceBalanceAvailable] = Field(
        None, description="可提现余额"
    )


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


class QueryOrderOrder(BaseResponse):
    order_id: Optional[str] = Field(None, description="订单号")
    create_time: Optional[int] = Field(None, description="创建时间")
    update_time: Optional[int] = Field(None, description="更新时间")
    status: Optional[int] = Field(None, description="当前状态")
    biz_type: Optional[int] = Field(None, description="业务类型0-短剧")
    order_fee: Optional[int] = Field(None, description="订单金额，单位分")
    coupon_fee: Optional[int] = Field(
        None, description="订单优惠金额，单位分(暂无此字段)"
    )
    paid_fee: Optional[int] = Field(None, description="用户支付金额")
    order_type: Optional[int] = Field(None, description="订单类型")
    refund_fee: Optional[int] = Field(
        None, description="当类型为退款单时表示退款金额，单位分"
    )
    paid_time: Optional[int] = Field(None, description="支付/退款时间，unix秒级时间戳")
    provide_time: Optional[int] = Field(None, description="发货时间")
    biz_meta: Optional[str] = Field(None, description="订单创建时传的信息")
    env_type: Optional[int] = Field(None, description="环境类型1-现网 2-沙箱")
    token: Optional[str] = Field(None, description="下单时米大师返回的token")
    left_fee: Optional[int] = Field(
        None, description="支付单类型时表示此单经过退款还剩余的金额，单位分"
    )
    wx_order_id: Optional[str] = Field(None, description="微信内部单号")
    channel_order_id: Optional[str] = Field(
        None, description="渠道单号，为用户微信支付详情页面上的商户单号"
    )
    wx_pay_order_id: Optional[str] = Field(
        None,
        alias="wxpay_order_id",
        description="微信支付交易单号，为用户微信支付详情页面上的交易单号",
    )
    sett_time: Optional[int] = Field(
        None, description="结算时间的秒级时间戳，大于0表示结算成功"
    )
    sett_state: Optional[JSONNumber] = Field(
        None, description="结算状态0-未开始结算 1-结算中 2-结算成功 3-待结算（与0相同）"
    )
    platform_fee_fen: Optional[int] = Field(
        None, description="虚拟支付技术服务费，单位为分"
    )
    cps_fee_fen: Optional[int] = Field(
        None, description="公众号、视频号平台的cps服务费，单位为分"
    )


class QueryOrderResponse(BaseResponse):
    order: Optional[QueryOrderOrder] = Field(None, description="订单信息")


class QueryOrderIdByIosOrderOrderInfoList(BaseResponse):
    out_trade_no: Optional[str] = Field(None, description="商家订单号")
    transaction_id: Optional[str] = Field(None, description="平台交易单号")
    web_order_line_item_id: Optional[str] = Field(
        None, description="苹果订阅支付单号（可选）"
    )
    original_transaction_id: Optional[str] = Field(None, description="原始平台交易单号")
    paid_time: Optional[str] = Field(None, description="支付时间，秒级时间戳")
    paid_fee: Optional[str] = Field(None, description="实付金额，单位为分")
    paid_currency: Optional[str] = Field(None, description="实付币种")


class QueryOrderIdByIosOrderResponse(BaseResponse):
    order_info_list: Optional[list[QueryOrderIdByIosOrderOrderInfoList]] = Field(
        None, description="查询到的订单列表，可能为空数组"
    )


class QueryPublishGoodsPublishItem(BaseResponse):
    id: Optional[str] = Field(None, description="道具id")
    publish_status: Optional[int] = Field(
        None, description="0-上传中 1-id已经存在 2-发布成功 3-发布失败"
    )
    err_msg: Optional[str] = Field(None, alias="errmsg", description="发布失败的原因")


class QueryPublishGoodsResponse(BaseResponse):
    publish_item: Optional[list[QueryPublishGoodsPublishItem]] = Field(
        None, description="发布的道具列表"
    )
    status: Optional[int] = Field(None, description="发布状态")


class QueryPunishmentReasonsRecoverySpecifications(BaseResponse):
    limitation_case_id: Optional[str] = Field(
        None,
        description="该条管控原因对应的单据号，可与管控流水通知中的 business_code 关联",
    )
    limitation_reason_type: Optional[str] = Field(
        None, description="该条管控原因所属的类型"
    )
    limitation_reason: Optional[str] = Field(None, description="该条管控原因的简要描述")
    limitation_reason_describe: Optional[str] = Field(
        None, description="该条管控原因的进一步说明，便于开发者理解为何被管控"
    )
    relate_limitations: Optional[Union[str, list[dict[str, JSONValue]]]] = Field(
        None, description="在该条管控原因下，具体受影响的能力列表"
    )
    other_relate_limitations: Optional[str] = Field(
        None,
        description="若该条原因下还有未被标准枚举覆盖的管控能力，则通过该字段补充说明",
    )
    recover_way: Optional[str] = Field(
        None,
        description="微信支付建议的处理路径，开发者据此去微信支付商户平台进一步处理",
    )
    recover_way_param: Optional[str] = Field(
        None,
        description="解脱路径对应的补充参数，例如尽调单号、申诉单号、有权机关信息或经营类型确认单号",
    )
    recover_help_url: Optional[str] = Field(
        None, description="若微信支付提供进一步说明页面，则通过该字段返回"
    )
    limitation_action_type: Optional[str] = Field(
        None, description="该条管控原因对应的管控生效方式"
    )
    limitation_start_date: Optional[str] = Field(
        None, description="当处置方式为延迟管控时返回的预计开始时间"
    )
    limitation_date: Optional[str] = Field(
        None, description="该条管控原因实际生效的时间"
    )


class QueryPunishmentReasonsResponse(BaseResponse):
    app_id: Optional[str] = Field(None, alias="appid", description="小程序 AppID")
    nickname: Optional[str] = Field(None, description="小程序昵称")
    merchant_code: Optional[str] = Field(None, description="微信支付商户号")
    limited_functions: Optional[list[str]] = Field(
        None, description="商户被管控能力列表"
    )
    other_limited_functions: Optional[str] = Field(
        None, description="商户其他被管控能力描述"
    )
    recovery_specifications: Optional[
        list[QueryPunishmentReasonsRecoverySpecifications]
    ] = Field(None, description="被管控原因及解脱路径列表")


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


class QuerySubscribeContractResponse(BaseResponse):
    authorization_state: Optional[str] = Field(None, description="SIGNED: 签约生效中")


class QueryTransferAccountAcctList(BaseResponse):
    transfer_account_name: Optional[str] = Field(None, description="充值账户名称")
    transfer_account_uid: Optional[JSONNumber] = Field(None, description="充值账户 uid")
    transfer_account_agency_id: Optional[int] = Field(
        None, description="充值账户服务商账号 id"
    )
    transfer_account_agency_name: Optional[str] = Field(
        None, description="充值账户服务商账号名称"
    )
    state: Optional[JSONNumber] = Field(
        None, description="0-待审核，1-审核通过，2-审核驳回"
    )
    bind_result: Optional[JSONNumber] = Field(
        None, description="1-绑定成功，2-绑定失败"
    )
    error_msg: Optional[str] = Field(None, description="错误信息")


class QueryTransferAccountResponse(BaseResponse):
    acct_list: Optional[list[QueryTransferAccountAcctList]] = Field(
        None, description="广告金充值账户列表"
    )


class QueryUploadGoodsUploadItem(BaseResponse):
    id: Optional[str] = Field(None, description="道具id")
    name: Optional[str] = Field(None, description="道具名称")
    price: Optional[int] = Field(None, description="道具单价，单位分")
    remark: Optional[str] = Field(None, description="道具备注")
    item_url: Optional[str] = Field(None, description="道具图片的url地址（微信转存后）")
    upload_status: Optional[int] = Field(
        None, description="0-上传中 1-id已经存在 2-上传成功 3-上传失败"
    )
    err_msg: Optional[str] = Field(None, alias="errmsg", description="上传失败的原因")


class QueryUploadGoodsResponse(BaseResponse):
    upload_item: Optional[list[QueryUploadGoodsUploadItem]] = Field(
        None, description="上传的道具列表"
    )
    status: Optional[int] = Field(
        None,
        description="0-无任务在运行 1-任务运行中 2-上传失败或部分失败（上传任务已经完成） 3-上传成功",
    )


class QueryUserBalanceResponse(BaseResponse):
    balance: Optional[JSONNumber] = Field(
        None, description="代币总余额，包括有价和赠送部分"
    )
    present_balance: Optional[JSONNumber] = Field(
        None, description="赠送账户的代币余额"
    )
    sum_save: Optional[int] = Field(None, description="累计有价货币充值数量")
    sum_present: Optional[int] = Field(None, description="累计赠送无价货币数量")
    sum_balance: Optional[JSONNumber] = Field(None, description="历史总增加的代币金额")
    sum_cost: Optional[JSONNumber] = Field(None, description="历史总消耗代币金额")
    first_save_flag: Optional[bool] = Field(
        None, description="是否满足首充活动标记。0:不满足。1:满足"
    )


class QueryWithdrawOrderResponse(BaseResponse):
    withdraw_no: Optional[str] = Field(None, description="提现单号")
    status: Optional[int] = Field(
        None, description="提现状态，1-创建成功，提现中 2-提现成功 3-提现失败"
    )
    withdraw_amount: Optional[str] = Field(None, description="提现金额")
    wx_withdraw_no: Optional[str] = Field(None, description="提现单的微信侧单号")
    withdraw_success_timestamp: Optional[str] = Field(
        None, description="提现单成功的秒级时间戳"
    )
    create_time: Optional[str] = Field(None, description="提现单创建时间")
    fail_reason: Optional[str] = Field(None, description="提现失败的原因")


class RefundOrderResponse(BaseResponse):
    refund_order_id: Optional[str] = Field(None, description="退款单号")
    refund_wx_order_id: Optional[str] = Field(None, description="退款单的微信侧单号")
    pay_order_id: Optional[str] = Field(None, description="该退款单对应的支付单单号")
    pay_wx_order_id: Optional[str] = Field(
        None, description="该退款单对应的支付单微信侧单号"
    )


class StartDownloadOrderResponse(BaseResponse):
    task_id: Optional[str] = Field(
        None, description="下载任务 ID，用于后续查询下载结果"
    )


class UploadVpFileResponse(BaseResponse):
    file_id: Optional[str] = Field(None, description="返回文件id")


class BindTransferAccoutRequest(BaseRequest):
    transfer_account_uid: Optional[int] = Field(None, description="充值账户 uid。")
    transfer_account_org_name: Optional[str] = Field(
        None, description="充值账户主体名称。"
    )
    env: Optional[int] = Field(
        None,
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。",
    )


class CancelCurrencyPayRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="用户的openid。")
    env: int = Field(description="0-正式环境 1-沙箱环境。")
    user_ip: str = Field(description="用户ip，例如1.1.1.1。")
    pay_order_id: str = Field(
        description="代币支付(调用currency_pay接口时)时传的order_id。"
    )
    order_id: str = Field(description="本次退款单的单号。")
    amount: int = Field(description="退款金额。")


class CancelSubscribeContractRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="用户的openid。")
    termination_reason: str = Field(description="解约原因。")
    product_id: str = Field(description="道具 id，需为订阅制道具。")
    out_contract_code: str = Field(description="签约时传入的协议号。")


class CompleteComplaintRequest(BaseRequest):
    env: int = Field(
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。"
    )
    complaint_id: str = Field(description="投诉id，获取投诉列表接口返回。")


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


class CreateWithdrawOrderRequest(BaseRequest):
    withdraw_no: str = Field(
        min_length=8,
        max_length=32,
        description="提现单单号，长度为[8,32]，字符只允许使用字母、数字、'_'、'-'。",
    )
    withdraw_amount: Optional[str] = Field(
        None,
        description="提现的金额，单位元，例如提现1分钱请使用0.01，允许不传，不传的情况下表示全额提现。",
    )
    env: int = Field(description="0-正式环境 1-沙箱环境。")


class CurrencyPayRequest(BaseRequest):
    open_id: Optional[str] = Field(None, alias="openid", description="用户的openid。")
    env: Optional[int] = Field(None, description="0-正式环境 1-沙箱环境。")
    user_ip: Optional[str] = Field(None, description="用户ip，例如:1.1.1.1。")
    amount: Optional[int] = Field(None, description="支付的代币数量。")
    order_id: Optional[str] = Field(None, description="订单号。")
    pay_item: Optional[str] = Field(None, alias="payitem", description="物品信息。")
    remark: Optional[str] = Field(None, description="备注。")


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


class GetComplaintDetailRequest(BaseRequest):
    env: int = Field(
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。"
    )
    complaint_id: str = Field(description="投诉id，get_complaint_list接口返回。")


class GetComplaintListRequest(BaseRequest):
    env: int = Field(
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。"
    )
    begin_date: str = Field(
        description='筛选开始时间，格式为yyyy-mm-dd,如"2023-01-01"。'
    )
    end_date: str = Field(description='筛选结束时间，格式为yyyy-mm-dd,如"2023-01-01"。')
    offset: int = Field(ge=0, description="筛选偏移，从0开始。")
    limit: int = Field(description="筛选最多返回条数。")


class GetNegotiationHistoryRequest(BaseRequest):
    env: int = Field(
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。"
    )
    complaint_id: str = Field(description="投诉id，get_complaint_list接口返回。")
    offset: int = Field(ge=0, description="筛选偏移，从0开始。")
    limit: int = Field(description="筛选最多返回条数。")


class GetUploadFileSignRequest(BaseRequest):
    env: int = Field(
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。"
    )
    wx_pay_url: str = Field(
        alias="wxpay_url", description='微信支付的图片地址格式为"。'
    )
    convert_cos: bool = Field(
        description="是否转存到cos，转存后可以获得图片的临时下载地址，30分钟有效。"
    )
    complaint_id: str = Field(description="对应的反馈投诉id。")


class NotifyProvideGoodsRequest(BaseRequest):
    order_id: Optional[str] = Field(None, description="下单时传的单号。")
    wx_order_id: Optional[str] = Field(
        None, description="微信内部单号(与order_id二选一)。"
    )
    env: int = Field(description="0-正式环境 1-沙箱环境。")


class PresentCurrencyRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="用户的openid。")
    env: int = Field(description="0-正式环境 1-沙箱环境。")
    order_id: str = Field(description="赠送单号。")
    amount: int = Field(description="赠送金额。")


class QueryAdverFundsRequest(BaseRequest):
    page: Optional[int] = Field(None, ge=1, description="查询页码，不小于 1。")
    page_size: Optional[int] = Field(None, description="每页记录数量。")
    filter: Optional[JSONObject] = Field(None, description="查询过滤条件。")
    env: Optional[int] = Field(
        None,
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。",
    )


class QueryBizBalanceRequest(BaseRequest):
    env: int = Field(
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。"
    )


class QueryDownloadOrderRequest(BaseRequest):
    task_id: str = Field(description="下载任务 ID，由 StartDownloadOrder 接口返回。")
    env: int = Field(description="环境标识：0=现网 /1=沙箱（用于基类签名校验）。")


class QueryFundsBillRequest(BaseRequest):
    page: int = Field(ge=1, description="查询页码，不小于 1。")
    page_size: int = Field(description="每页记录数量。")
    filter: JSONObject = Field(description="查询过滤条件。")
    env: int = Field(
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。"
    )


class QueryOrderRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="用户的openid。")
    env: int = Field(description="0-正式环境 1-沙箱环境。")
    order_id: Optional[str] = Field(None, description="创建的订单号。")
    wx_order_id: Optional[str] = Field(
        None, description="微信内部单号(与order_id二选一)。"
    )


class QueryOrderIdByIosOrderRequest(BaseRequest):
    ios_order_id: JSONValue = Field(description="ios 订单侧订单号。")


class QueryPublishGoodsRequest(BaseRequest):
    env: int = Field(description="0-正式环境 1-沙箱环境。")


class QueryRecoverBillRequest(BaseRequest):
    page: int = Field(ge=1, description="查询页码，不小于 1。")
    page_size: int = Field(description="每页记录数量。")
    filter: JSONObject = Field(description="查询过滤条件。")
    env: int = Field(
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。"
    )


class QuerySubscribeContractRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="用户的openid。")
    product_id: str = Field(description="道具 id，需为订阅制道具。")
    out_contract_code: str = Field(description="签约时传入的协议号。")


class QueryTransferAccountRequest(BaseRequest):
    env: int = Field(
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。"
    )


class QueryUploadGoodsRequest(BaseRequest):
    env: int = Field(description="0-正式环境 1-沙箱环境。")


class QueryUserBalanceRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="用户的openid。")
    env: int = Field(description="0-正式环境 1-沙箱环境。")
    user_ip: str = Field(description="用户ip，例如:1.1.1.1。")


class QueryWithdrawOrderRequest(BaseRequest):
    withdraw_no: str = Field(description="提现单单号。")
    env: int = Field(description="0-正式环境 1-沙箱环境。")


class RefundOrderRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="下单时的用户openid。")
    order_id: Optional[str] = Field(
        None,
        description="下单时的单号，即jsapi接口传入的OutTradeNo，与wx_order_id字段二选一。",
    )
    wx_order_id: Optional[str] = Field(
        None, description="支付单对应的微信侧单号，与order_id字段二选一。"
    )
    refund_order_id: str = Field(
        min_length=8,
        max_length=32,
        description="本次退款时需要传的单号，长度为[8,32]，字符只允许使用字母、数字、'_'、'-'。",
    )
    left_fee: int = Field(
        description="当前单剩余可退金额，单位分，可以通过调用query_order接口查到。"
    )
    refund_fee: int = Field(
        gt=0, description="本次退款金额（分），必须大于 0 且不超过 left_fee。"
    )
    biz_meta: str = Field(
        max_length=1024,
        description="商家自定义数据，传入后可在query_order接口查询时原样返回，长度需要[0,1024]。",
    )
    refund_reason: str = Field(
        description="退款原因：0 暂无描述，1 产品问题，2 售后问题，3 用户意愿，4 价格问题，5 其他。"
    )
    req_from: str = Field(
        description="退款来源，当前仅支持以下值 1-人工客服退款，即用户电话给客服，由客服发起退款流程 2-用户自己发起退款流程 3-其它。"
    )
    env: int = Field(description="0-正式环境 1-沙箱环境。")

    @model_validator(mode="after")
    def check_refund_amount(self):
        if self.refund_fee > self.left_fee:
            raise ValueError("退款金额不能超过当前单剩余可退金额")
        return self


class ResponseComplaintRequest(BaseRequest):
    env: int = Field(
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。"
    )
    complaint_id: str = Field(description="投诉id，get_complaint_list接口返回。")
    response_content: str = Field(description="回复内容。")
    response_images: List[JSONValue] = Field(
        description="每一项的内容为string，传upload_vp_file接口返回的file_id。"
    )


class SendSubscribePrePaymentRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="用户的openid。")
    deduct_price: int = Field(description="金额/分，属于 [100，道具价格]。")
    product_id: str = Field(description="道具 id，需为订阅制道具。")
    out_contract_code: str = Field(description="签约时传入的协议号。")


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


class StartPublishGoodsRequest(BaseRequest):
    publish_item: List[JSONObject] = Field(description="发布的商品列表。")
    env: int = Field(description="0-正式环境 1-沙箱环境。")


class StartUploadGoodsRequest(BaseRequest):
    upload_item: List[JSONObject] = Field(description="上传的商品列表。")
    env: int = Field(description="0-正式环境 1-沙箱环境。")


class SubmitSubscribePayOrderRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="用户的openid。")
    offer_id: str = Field(
        description="在米大师侧申请的应用 id, mp-支付基础配置中的offerid。"
    )
    buy_quantity: int = Field(description="购买数量，填：1。")
    env: Optional[int] = Field(
        None, description="环境配置, 0 正式环境, 仅支持正式环境。"
    )
    currency_type: str = Field(description="币种，填：CNY。")
    product_id: str = Field(description="订阅道具ID。")
    deduct_price: int = Field(description="扣款金额(分), 属于 [1，道具价格]。")
    order_id: str = Field(description="业务订单号。")
    attach: str = Field(description="透传数据, 发货通知时会透传给开发者。")


class UploadVpFileRequest(BaseRequest):
    env: int = Field(
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。"
    )
    base64_img: str = Field(
        description="经base64编码后的图片内容，使用这个字段最多只能传1m的图片，超过1m请使用img_url字段。"
    )
    img_url: str = Field(
        description="图片url，需要能直接下载，不能是返回302等返回码的地址，最高允许传2m图片（优先使用img_url）。"
    )
    file_name: str = Field(description="图片名称。")

    @field_validator("base64_img")
    @classmethod
    def check_image_size(cls, value: str) -> str:
        # Base64 每四个字符表示三个字节，末尾的填充不计入图片长度。
        encoded = "".join(value.split()).rstrip("=")
        if len(encoded) * 3 // 4 > 1024 * 1024:
            raise ValueError("base64_img 图片不能超过 1 MiB")
        return value
