from typing import List, Optional

from pydantic import Field, model_validator

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class IdCardInfoFields(RequestFields, total=False):
    id_card_copy: Optional[str]
    id_card_national: Optional[str]
    id_card_name: Optional[str]
    id_card_number: Optional[str]
    id_card_valid_time: Optional[str]
    id_card_address: Optional[str]
    id_card_valid_time_begin: Optional[str]


class IdDocInfoFields(RequestFields, total=False):
    id_doc_name: Optional[str]
    id_doc_number: Optional[str]
    id_doc_copy: Optional[str]
    doc_period_end: Optional[str]
    doc_period_begin: Optional[str]
    id_doc_address: Optional[str]
    id_doc_copy_back: Optional[str]


class AccountInfoFields(RequestFields, total=False):
    bank_account_type: Optional[str]
    account_bank: Optional[str]
    account_name: Optional[str]
    bank_address_code: Optional[str]
    bank_branch_id: Optional[str]
    bank_name: Optional[str]
    account_number: Optional[str]


class ContactInfoFields(RequestFields, total=False):
    contact_type: Optional[str]
    contact_name: Optional[str]
    contact_id_doc_type: Optional[str]
    contact_id_card_number: Optional[str]
    contact_id_doc_copy: Optional[str]
    contact_id_doc_copy_back: Optional[str]
    contact_id_doc_period_begin: Optional[str]
    contact_id_doc_period_end: Optional[str]
    business_authorization_letter: Optional[str]
    mobile_phone: Optional[str]
    contact_email: Optional[str]


class BusinessLicenseFields(RequestFields, total=False):
    business_license_copy: Optional[str]
    business_license_number: Optional[str]
    merchant_name: Optional[str]
    legal_person: Optional[str]
    company_address: Optional[str]
    business_time: Optional[str]
    cert_type: Optional[str]


class QualificationFields(RequestFields, total=False):
    qualification_type: Optional[str]
    qualifications: Optional[str]


class ExtRegisterInfoFields(RequestFields, total=False):
    door_head_file_id: Optional[str]
    store_file_id: Optional[str]
    online_pay_file_id: Optional[str]
    merchant_scale: Optional[str]
    authorization_letter_file_id: Optional[str]


class BillSignatureParams(BaseRequest):
    pay_sig: str = Field(min_length=1, description="支付签名")


class CreateWqfLinkResponse(BaseResponse):
    url: Optional[str] = Field(None, description="资源链接")
    expire_time: Optional[str] = Field(None, description="过期时间")


class DownloadBillResponse(BaseResponse):
    success_bill_url: Optional[str] = Field(
        None,
        description="微信支付渠道支付成功订单下载链接，包括支付成功时间在当天的订单",
    )
    refund_bill_url: Optional[str] = Field(
        None, description="微信支付渠道退款单下载链接，发起退款成功在当天的退款单"
    )
    all_bill_url: Optional[str] = Field(
        None, description="包括微信支付渠道支付成功和退款单的下载链接"
    )
    fund_bill_url: Optional[str] = Field(
        None, description="微信支付渠道的资金账单下载链接"
    )
    ended_day_avail_amt: Optional[JSONNumber] = Field(
        None, description="日终账户可提现金额"
    )
    ended_day_frozen_amt: Optional[JSONNumber] = Field(
        None, description="日终账户待结算金额"
    )
    ended_day_total_amt: Optional[int] = Field(
        None, description="日终账户总金额，等于日终账户可提现金额+日终账户待结算金额"
    )
    profit_sharing_bill_url: Optional[str] = Field(
        None, description="分账成功订单下载链接，包括分账成功时间在当天的订单"
    )
    profit_refund_bill_url: Optional[str] = Field(
        None, description="分账回退单下载链接，发起分账回退成功在当天的退款单"
    )
    bank_pay_fund_bill_url: Optional[str] = Field(
        None, alias="bankpay_fund_bill_url", description="银行转账渠道资金帐单下载链接"
    )


class GetAppKeyResponse(BaseResponse):
    app_key: Optional[str] = Field(None, alias="appkey", description="现网AppKey")
    sandbox_app_key: Optional[str] = Field(
        None, alias="sandbox_appkey", description="沙箱AppKey"
    )


class GetMchBalanceBalanceList(BaseResponse):
    balance_type: Optional[str] = Field(None, description="资金类型")
    amount: Optional[str] = Field(None, description="金额值")
    currency: Optional[str] = Field(None, description="货币类型")


class GetMchBalanceResponse(BaseResponse):
    balance_list: Optional[list[GetMchBalanceBalanceList]] = Field(
        None, description="账户资金"
    )


class GetMchInfoMchList(BaseResponse):
    sub_mch_id: Optional[str] = Field(
        None,
        alias="sub_mchid",
        description="商户号 注：有商户号不代表已开通成功，当 wxpay_status 值为 “完成” 才能使用",
    )
    company_name: Optional[str] = Field(None, description="企业名称")
    bank_name: Optional[str] = Field(None, description="开户银行")
    bank_account: Optional[str] = Field(
        None, description="银行账号 脱敏处理，仅保留前两位和后两位，中间用 * 代替"
    )
    wx_pay_status: Optional[str] = Field(
        None, alias="wxpay_status", description="微信支付开通状态"
    )
    bank_transfer_status: Optional[str] = Field(None, description="银行转账开通状态")


class GetMchInfoResponse(BaseResponse):
    mch_list: Optional[list[GetMchInfoMchList]] = Field(None, description="商户列表")
    total: Optional[int] = Field(None, description="总数")


class GetOrderAmount(BaseResponse):
    order_amount: Optional[int] = Field(None, description="订单总金额")
    payer_amount: Optional[int] = Field(None, description="用户支付金额")
    currency: Optional[str] = Field(None, description="货币类型")


class GetOrderResponse(BaseResponse):
    app_id: Optional[str] = Field(
        None, alias="appid", min_length=1, max_length=32, description="小程序ID"
    )
    mch_id: Optional[str] = Field(
        None, alias="mchid", min_length=1, max_length=32, description="微信商户号"
    )
    out_trade_no: Optional[str] = Field(
        None, min_length=6, max_length=32, description="商户订单号"
    )
    order_id: Optional[str] = Field(
        None, min_length=1, max_length=32, description="B2b支付订单号"
    )
    pay_status: Optional[str] = Field(
        None, min_length=1, max_length=32, description="订单状态，长度限制[1,32]"
    )
    pay_time: Optional[str] = Field(
        None, min_length=1, max_length=32, description="支付完成时间"
    )
    attach: Optional[str] = Field(
        None, min_length=1, max_length=128, description="附加数据"
    )
    payer_open_id: Optional[str] = Field(
        None, alias="payer_openid", description="支付者"
    )
    amount: Optional[GetOrderAmount] = Field(None, description="订单金额")
    wx_pay_transaction_id: Optional[str] = Field(
        None, alias="wxpay_transaction_id", description="微信支付订单号"
    )
    env: Optional[JSONNumber] = Field(None, description="订单环境")
    settle_status: Optional[int] = Field(None, description="结算状态")
    settle_finish_time: Optional[str] = Field(None, description="结算完成时间")
    platform_profit_percent: Optional[JSONNumber] = Field(
        None, description="技术服务费率"
    )
    platform_profit_fee: Optional[int] = Field(None, description="技术服务费")
    bank_type: Optional[str] = Field(None, description="银行类型")


class GetRefundAmount(BaseResponse):
    order_amount: Optional[int] = Field(None, description="订单总金额，单位为分")
    refund_amount: Optional[int] = Field(
        None, description="退款金额，单位为分，可以做部分退款"
    )
    currency: Optional[str] = Field(None, description='货币类型，仅支持人民币"CNY"')


class GetRefundRefundChannelInfo(BaseResponse):
    channel: Optional[str] = Field(None, description="退款渠道")
    user_received_account: Optional[str] = Field(None, description="退款入账账户")
    funds_account: Optional[str] = Field(None, description="资金账户")


class GetRefundResponse(BaseResponse):
    refund_id: Optional[str] = Field(
        None, min_length=1, max_length=32, description="B2b支付退款单号"
    )
    out_refund_no: Optional[str] = Field(
        None, min_length=6, max_length=32, description="商户退款单号"
    )
    order_id: Optional[str] = Field(
        None, min_length=1, max_length=32, description="B2b支付订单号"
    )
    out_trade_no: Optional[str] = Field(
        None, min_length=6, max_length=32, description="商户订单号"
    )
    create_time: Optional[str] = Field(
        None, min_length=1, max_length=32, description="退款创建时间"
    )
    refund_time: Optional[str] = Field(
        None, min_length=1, max_length=32, description="退款成功时间"
    )
    refund_status: Optional[str] = Field(
        None, min_length=1, max_length=32, description="退款状态"
    )
    refund_desc: Optional[str] = Field(
        None, min_length=1, max_length=256, description="退款说明"
    )
    amount: Optional[GetRefundAmount] = Field(None, description="金额信息")
    wx_pay_refund_id: Optional[str] = Field(
        None,
        alias="wxpay_refund_id",
        min_length=1,
        max_length=32,
        description="微信支付退款单号",
    )
    reverse_sett_state: Optional[JSONNumber] = Field(
        None,
        description="技术服务费回退状态，枚举值： 0：技术服务费未回退 1：技术服务费回退处理中 2：技术服务费回退成功 3：无需回退技术服务费",
    )
    reverse_sett_finish_time: Optional[str] = Field(
        None,
        description="技术服务费回退完成时间，当技术服务费回退状态为成功时有返回，标准北京时间，时区为东八区，格式为yyyy-MM-dd HH:mm:ss",
    )
    platform_profit_percent: Optional[JSONNumber] = Field(
        None,
        description="技术服务费率，万分比（比如 60 指的是 0.60%），当技术服务费回退状态为成功时有返回",
    )
    reverse_sett_amt: Optional[int] = Field(
        None, description="回退技术服务费，单位为分，当技术服务费回退状态为成功时有返回"
    )
    refund_channel_info: Optional[GetRefundRefundChannelInfo] = Field(
        None, description="退款渠道信息，仅支付方式为微信支付且订单退款成功后返回"
    )
    description: Optional[str] = Field(None, description="退款商品描述")


class GetWqfChargeFeeResponse(BaseResponse):
    merchant_name: Optional[str] = Field(None, description="商户名称")
    certified_charge_fee_numerator: Optional[int] = Field(
        None, description="认证费率分子"
    )
    uncertified_charge_fee_numerator: Optional[int] = Field(
        None, description="未认证的费率分子"
    )
    effect_time: Optional[str] = Field(None, description="生效时间")
    expire_time: Optional[str] = Field(None, description="过期时间")


class QueryProfitSharingAccountAccountList(BaseResponse):
    sharing_account_type: Optional[str] = Field(
        None, description='枚举值："PAYEE_TYPE_EXTERNAL_USER" - 外部用户'
    )
    sharing_account: Optional[str] = Field(
        None, description="类型为外部用户时，表示个人 openid"
    )
    add_time: Optional[int] = Field(None, description="添加时间")
    update_time: Optional[int] = Field(None, description="更新时间")
    name: Optional[str] = Field(
        None, description="类型为外部商户时，返回对应的商户名称"
    )


class QueryProfitSharingAccountResponse(BaseResponse):
    account_list: Optional[list[QueryProfitSharingAccountAccountList]] = Field(
        None, description="包含多个RetailProfitSharingAccountInfo对象"
    )


class QueryProfitSharingOrderResponse(BaseResponse):
    order_status: Optional[int] = Field(None, description="分帐状态")


class QueryProfitSharingRemainAmtResponse(BaseResponse):
    remain_amt: Optional[int] = Field(None, description="冻结金额，单位：分")


class QueryRefundProfitSharingOrderResponse(BaseResponse):
    order_status: Optional[int] = Field(None, description="订单状态")


class QueryWithdrawResponse(BaseResponse):
    out_withdraw_no: Optional[str] = Field(
        None, min_length=6, max_length=32, description="外部提现单号"
    )
    withdraw_amount: Optional[JSONNumber] = Field(None, description="提现金额")
    status: Optional[str] = Field(None, description="提现状态")
    fail_reason: Optional[str] = Field(
        None, description="提现失败原因（仅当提现状态为 WITHDRAW_FAIL 时返回）"
    )


class RefundOrderResponse(BaseResponse):
    refund_id: Optional[str] = Field(
        None, min_length=1, max_length=32, description="B2b支付退款单号"
    )
    out_refund_no: Optional[str] = Field(
        None, min_length=6, max_length=32, description="商户退款单号"
    )
    order_id: Optional[str] = Field(
        None, min_length=1, max_length=32, description="B2b支付订单号"
    )
    out_trade_no: Optional[str] = Field(
        None, min_length=1, max_length=32, description="商户订单号"
    )


class RetailGetMchOrderListInnerRespSubMerchantRegistrationStatusAccountValidation(
    BaseResponse
):
    account_name: Optional[str] = Field(None, description="账户名称")
    account_no: Optional[str] = Field(None, description="账号")
    pay_amount: Optional[JSONNumber] = Field(None, description="支付金额")
    destination_account_number: Optional[str] = Field(None, description="目的账号")
    destination_account_name: Optional[str] = Field(None, description="目的账户名")
    destination_account_bank: Optional[str] = Field(None, description="目的银行")
    city: Optional[str] = Field(None, description="城市")
    remark: Optional[str] = Field(None, description="标志")
    deadline: Optional[str] = Field(None, description="截止日期")


class RetailGetMchOrderListInnerRespSubMerchantRegistrationStatusAuditDetail(
    BaseResponse
):
    param_name: Optional[str] = Field(None, description="参数名称")
    reject_reason: Optional[str] = Field(None, description="驳回理由")


class RetailGetMchOrderListInnerRespSubMerchantRegistrationStatus(BaseResponse):
    applyment_state: Optional[str] = Field(
        None, max_length=32, description="二级商户进件申请状态，尚无状态时可返回空串"
    )
    applyment_state_desc: Optional[str] = Field(
        None, max_length=1024, description="申请状态描述"
    )
    sign_state: Optional[str] = Field(
        None, max_length=16, description="二级商户签约状态"
    )
    sign_url: Optional[str] = Field(
        None, max_length=256, description="二级商户签约链接"
    )
    sub_mch_id: Optional[str] = Field(
        None, alias="sub_mchid", max_length=32, description="电商平台二级商户号"
    )
    account_validation: Optional[
        RetailGetMchOrderListInnerRespSubMerchantRegistrationStatusAccountValidation
    ] = Field(None, description="汇款账户验证信息")
    audit_detail: Optional[
        list[RetailGetMchOrderListInnerRespSubMerchantRegistrationStatusAuditDetail]
    ] = Field(None, description="驳回原因详情")
    legal_validation_url: Optional[str] = Field(
        None, max_length=256, description="法定代表人验证链接"
    )


class RetailGetMchOrderListInnerResp(BaseResponse):
    sub_merchant_registration_status: Optional[
        RetailGetMchOrderListInnerRespSubMerchantRegistrationStatus
    ] = Field(None, description="申请状态")


class RetailGetMchOrderListWqfRegisterStatement(BaseResponse):
    wqf_register_state: Optional[JSONNumber] = Field(
        None, description="银行转账开通状态"
    )
    wqf_register_state_desc: Optional[str] = Field(
        None, description="银行转账开通状态描述"
    )
    request_no: Optional[str] = Field(None, description="银行转账开通单号")


class RetailGetMchOrderList(BaseResponse):
    status: Optional[int] = Field(
        None,
        description="0-初始化 1-资料校验中 2-待账户验证 3-审核中 4-已驳回 5-待签约 6-完成 7-已冻结 8-已作废 9-完成前平台额外准备",
    )
    inner_resp: Optional[RetailGetMchOrderListInnerResp] = Field(
        None, description="订单关联的商户信息"
    )
    wqf_register_statement: Optional[RetailGetMchOrderListWqfRegisterStatement] = Field(
        None, description="银行转账开通状态，仅开通银行转账（即 open_type = 1）时返回"
    )
    wx_pay_rate: Optional[JSONNumber] = Field(
        None, description="微信支付技术服务费率，万分比，比如 40 指的是 0.40%"
    )
    wqf_certified_rate: Optional[JSONNumber] = Field(
        None,
        description="银行转账技术服务费率，开通银行转账后返回，万分比，比如 40 指的是 0.40%",
    )
    bind_scene_status: Optional[int] = Field(
        None,
        description="与小程序关联状态 1-关联申请中 2-关联失败 3-待商户号超管同意 4-待小程序超管同意 5-关联中 6-已关联",
    )


class RetailGetMchOrderResponse(BaseResponse):
    list: Optional[List[RetailGetMchOrderList]] = Field(None, description="订单列表")
    total: Optional[int] = Field(None, description="返回订单总数")


class RetailRegisterMchResponse(BaseResponse):
    order_no: Optional[str] = Field(None, description="进件申请单号 可用于查询进件状态")


class RetailUploadMchFileResponse(BaseResponse):
    file_id: Optional[str] = Field(None, description="文件 id")


class UpdateWqfChargeFeeResponse(BaseResponse):
    merchant_name: Optional[str] = Field(None, description="商户名称")
    certified_charge_fee_numerator: Optional[int] = Field(
        None, description="认证费率分子"
    )
    uncertified_charge_fee_numerator: Optional[int] = Field(
        None, description="未认证的费率分子"
    )
    effect_time: Optional[str] = Field(None, description="生效时间")
    expire_time: Optional[str] = Field(None, description="过期时间")


class AddProfitSharingAccountRequest(BaseRequest):
    profit_sharing_relation_type: str = Field(description="分账接收方关系类型。")
    payee_type: str = Field(description="分账接收方类型。")
    payee_id: str = Field(description="分账接收方标识。")
    payee_name: Optional[str] = Field(
        None, description="分账接收方名称（分账接收方为商户号时必填）。"
    )


class CloseB2BOrderRequest(BaseRequest):
    mch_id: str = Field(alias="mchid", description="调用账号的商户号")
    out_trade_no: Optional[str] = Field(None, description="商户订单号。")
    order_id: Optional[str] = Field(None, description="B2b支付订单号。")


class CreateProfitSharingOrderRequest(BaseRequest):
    mch_id: str = Field(alias="mchid", description="子商户id。")
    out_trade_no: str = Field(description="支付单 id。")
    profit_fee: int = Field(description="分账费用。")
    receiver_type: str = Field(description="分账接收方类型。")
    receiver_account: str = Field(description="分账接收方账号。")


class CreateWqfLinkRequest(BaseRequest):
    request_no: str = Field(description="银行转账开通单号。")


class DelProfitSharingAccountRequest(BaseRequest):
    payee_type: str = Field(description="分账接收方类型。")
    payee_id: str = Field(description="分账接收方标识。")


class DownloadBillRequest(BaseRequest):
    mch_id: str = Field(alias="mchid", description="调用账号的商户号")
    bill_date: str = Field(description="账单日期，格式:yyyymmdd。")


class FinishProfitSharingOrderRequest(BaseRequest):
    mch_id: str = Field(alias="mchid", description="子商户id。")
    out_trade_no: str = Field(description="订单 id。")


class GetAppKeyRequest(BaseRequest):
    mch_id: str = Field(alias="mchid", description="调用账号的商户号")


class GetMchBalanceRequest(BaseRequest):
    mch_id: str = Field(alias="mchid", description="调用账号的商户号")


class GetOrderRequest(BaseRequest):
    mch_id: str = Field(alias="mchid", description="调用账号的商户号")
    out_trade_no: Optional[str] = Field(
        None,
        min_length=6,
        max_length=32,
        description="商户订单号（6 至 32 个字符），与 order_id 二选一。",
    )
    order_id: Optional[str] = Field(
        None,
        min_length=1,
        max_length=32,
        description="B2B 支付订单号（1 至 32 个字符），与 out_trade_no 二选一。",
    )

    @model_validator(mode="after")
    def check_order_identifier(self):
        if (self.order_id is None) == (self.out_trade_no is None):
            raise ValueError("order_id 与 out_trade_no 必须二选一")
        return self


class GetRefundRequest(BaseRequest):
    mch_id: str = Field(alias="mchid", description="调用账号的商户号")
    out_refund_no: str = Field(description="商户退款单号。")
    refund_id: Optional[str] = Field(None, description="B2b支付退款单号。")


class GetWqfChargeFeeRequest(BaseRequest):
    sub_mch_id: str = Field(alias="sub_mchid", description="商户号。")


class ManualWithdrawRequest(BaseRequest):
    mch_id: str = Field(alias="mchid", description="调用账号的商户号")
    withdraw_amount: int = Field(gt=0, description="提现金额，单位为分，金额需大于0。")
    out_withdraw_no: str = Field(description="外部提现单号。")


class QueryProfitSharingAccountRequest(BaseRequest):
    offset: Optional[int] = Field(
        0, description="分账方数据起始位置的偏移量，默认值为0。"
    )
    limit: Optional[int] = Field(
        10, description="返回分账方数据的最大条数，默认值为10。"
    )


class QueryProfitSharingOrderRequest(BaseRequest):
    out_trade_no: str = Field(description="支付单 id。")
    receiver_type: str = Field(description="分账接收方类型。")
    receiver_account: str = Field(description="分账接收方账号。")
    mch_id: str = Field(alias="mchid", description="调用账号的商户号")


class QueryProfitSharingRemainAmtRequest(BaseRequest):
    mch_id: str = Field(alias="mchid", description="子商户id。")
    out_trade_no: str = Field(description="订单 id。")


class QueryRefundProfitSharingOrderRequest(BaseRequest):
    out_trade_no: str = Field(description="订单 id。")
    out_refund_no: str = Field(description="退款单 id。")
    mch_id: str = Field(alias="mchid", description="商户号 id。")
    payee_type: str = Field(description="退款分账方类型。")
    payee_id: str = Field(description="退款分账方 id。")


class QueryWithdrawRequest(BaseRequest):
    mch_id: str = Field(alias="mchid", description="调用账号的商户号")
    out_withdraw_no: str = Field(description="外部提现单号。")


class RefundOrderRequest(BaseRequest):
    mch_id: str = Field(alias="mchid", description="调用账号的商户号")
    out_trade_no: Optional[str] = Field(None, description="商户订单号。")
    order_id: Optional[str] = Field(None, description="B2b支付订单号。")
    out_refund_no: str = Field(description="商户退款单号。")
    refund_amount: int = Field(description="退款金额。")
    refund_from: int = Field(
        description="退款来源，枚举值 1：人工客服退款 2：用户自己退款 3：其他。"
    )
    refund_reason: Optional[int] = Field(
        None,
        description="退款原因：0 暂无描述，1 产品问题，2 售后问题，3 用户意愿，4 价格问题，5 其他。",
    )
    description: Optional[str] = Field(None, description="退款商品描述。")


class RefundProfitSharingRequest(BaseRequest):
    out_trade_no: str = Field(description="订单 id。")
    out_refund_no: str = Field(description="退款单 id。")
    payee_type: str = Field(description="退款分账方类型。")
    payee_id: str = Field(description="退款分账方 id。")
    mch_id: str = Field(alias="mchid", description="商户号 id。")
    refund_amt: int = Field(description="退款金额。")


class RegisterOnlyWqfRequest(BaseRequest):
    out_registration_id: str = Field(description="订单号，原有进件订单号。")


class RetailGetMchOrderRequest(BaseRequest):
    out_registration_id: Optional[str] = Field(
        None,
        description="订单号，某个特定的进件订单号（不填则表示拉出当前小程序的所有进件单）。",
    )
    page_index: Optional[int] = Field(None, description="分页拉取偏移。")
    page_size: Optional[int] = Field(None, description="分页拉取总量限制。")


class RetailRegisterMchRequest(BaseRequest):
    id_doc_type_num: int = Field(
        description="法人证件类型：0 或 1 大陆身份证，2 护照，3 香港居民来往内地通行证，4 澳门居民来往内地通行证，5 台湾居民来往大陆通行证。仅 open_type=0 另支持 6 外国人居留证、7 港澳居民证、8 台湾居民证。"
    )
    id_card_info: Optional[RequestObject[IdCardInfoFields]] = Field(
        None, description="经营者/法人身份证信息。"
    )
    id_doc_info: Optional[RequestObject[IdDocInfoFields]] = Field(
        None, description="经营者/法人其他类型证件信息。"
    )
    account_info: RequestObject[AccountInfoFields] = Field(description="结算银行账户。")
    contact_info: RequestObject[ContactInfoFields] = Field(
        description="超级管理员信息。"
    )
    business_license: RequestObject[BusinessLicenseFields] = Field(
        description="营业执照。"
    )
    merchant_short_name: str = Field(
        alias="merchant_shortname", description="商户名缩写。"
    )
    organization_type: bool = Field(description="主体类型。")
    qualification: RequestObject[QualificationFields] = Field(
        description="行业特殊资质资料。"
    )
    business_addition_desc: Optional[str] = Field(None, description="补充说明。")
    business_addition_pics: Optional[str] = Field(
        None, description="补充材料 材料图片id可通过上传商户图片API获取获取。"
    )
    open_type: int = Field(description="开通支付方式。")
    ext_register_info: RequestObject[ExtRegisterInfoFields] = Field(
        description="补充信息。"
    )
    client_ip: str = Field(description="商户 ip 地址。")
    launch_poll_task: Optional[bool] = Field(None, description="是否启动轮询任务。")
    ignore_same_entity: Optional[bool] = Field(None, description="是否忽略同主体校验。")


class RetailUploadMchFileRequest(BaseRequest):
    file_name: str = Field(description="文件名。")
    file: str = Field(description="文件二进制流的 Base64 编码。")


class SetAutoWithdrawRequest(BaseRequest):
    mch_id: str = Field(alias="mchid", description="调用账号的商户号")
    status: Optional[int] = Field(None, description="自动提现状态。")
    retain_amt: Optional[int] = Field(None, description="留存额。")


class SetMchProfitRateRequest(BaseRequest):
    sub_mch_id: str = Field(alias="sub_mchid", description="商户号。")
    profit_rate: int = Field(description="费率 万分比，比如 40 指的是 0.40%。")


class UpdateWqfChargeFeeRequest(BaseRequest):
    sub_mch_id: str = Field(alias="sub_mchid", description="商户号。")
    certified_charge_fee_numerator: int = Field(
        ge=22,
        le=40,
        description="认证费率分子 认证门店的费率分子，分母统一为10000，certified_charge_fee_numerator 取值范围应该大于等于22，小于等于40。",
    )
