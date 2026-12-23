"""小程序 B2B 支付账单的数据模型."""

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
    """经营者/法人身份证信息.

    Attributes:
        id_card_copy: 身份证人像面图片。
        id_card_national: 身份证国徽面图片。
        id_card_name: 身份证姓名。
        id_card_number: 身份证号码。
        id_card_valid_time: 身份证有效期。
        id_card_address: 身份证地址。
        id_card_valid_time_begin: 身份证有效期开始日期。
    """

    id_card_copy: Optional[str]
    id_card_national: Optional[str]
    id_card_name: Optional[str]
    id_card_number: Optional[str]
    id_card_valid_time: Optional[str]
    id_card_address: Optional[str]
    id_card_valid_time_begin: Optional[str]


class IdDocInfoFields(RequestFields, total=False):
    """经营者/法人其他类型证件信息.

    Attributes:
        id_doc_name: 证件姓名。
        id_doc_number: 证件号码。
        id_doc_copy: 证件正面图片。
        doc_period_end: 证件有效期结束日期。
        doc_period_begin: 证件有效期开始日期。
        id_doc_address: 证件居住地址。
        id_doc_copy_back: 证件背面图片。
    """

    id_doc_name: Optional[str]
    id_doc_number: Optional[str]
    id_doc_copy: Optional[str]
    doc_period_end: Optional[str]
    doc_period_begin: Optional[str]
    id_doc_address: Optional[str]
    id_doc_copy_back: Optional[str]


class AccountInfoFields(RequestFields, total=False):
    """结算银行账户的字段.

    Attributes:
        bank_account_type: 银行账户类型。
        account_bank: 开户银行。
        account_name: 开户名称。
        bank_address_code: 银行地区编码。
        bank_branch_id: 开户行联行号。
        bank_name: 银行名称。
        account_number: 银行帐号。
    """

    bank_account_type: Optional[str]
    account_bank: Optional[str]
    account_name: Optional[str]
    bank_address_code: Optional[str]
    bank_branch_id: Optional[str]
    bank_name: Optional[str]
    account_number: Optional[str]


class ContactInfoFields(RequestFields, total=False):
    """超级管理员信息.

    Attributes:
        contact_type: 联系人类型。
        contact_name: 超级管理员姓名。
        contact_id_doc_type: 联系人证件类型。
        contact_id_card_number: 超级管理员身份证件号码。
        contact_id_doc_copy: 联系人证件正面。
        contact_id_doc_copy_back: 超级管理员证件反面照片,当超级管理员类型是经办人时，请上传超级管理员证件的反面照片。
        contact_id_doc_period_begin: 超级管理员证件有效期开始时间 当超级管理员类型是经办人时，请上传证件有效期开始时间。
        contact_id_doc_period_end: 联系人证件有效期终点。
        business_authorization_letter: 业务办理授权函。
        mobile_phone: 手机号码。
        contact_email: 联系邮箱。
    """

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
    """营业执照的字段.

    Attributes:
        business_license_copy: 营业执照副本。
        business_license_number: 营业执照编号。
        merchant_name: 商户名称。
        legal_person: 经营者/法定代表人姓名。
        company_address: 公司地址。
        business_time: 营业时间。
        cert_type: 证件类型。
    """

    business_license_copy: Optional[str]
    business_license_number: Optional[str]
    merchant_name: Optional[str]
    legal_person: Optional[str]
    company_address: Optional[str]
    business_time: Optional[str]
    cert_type: Optional[str]


class QualificationFields(RequestFields, total=False):
    """行业特殊资质资料的字段.

    Attributes:
        qualification_type: 资质类型。
        qualifications: 资质材料。
    """

    qualification_type: Optional[str]
    qualifications: Optional[str]


class ExtRegisterInfoFields(RequestFields, total=False):
    """补充信息.

    Attributes:
        door_head_file_id: 门头照片文件 ID。
        store_file_id: 存储文件 ID。
        online_pay_file_id: 网上支付凭证文件 ID。
        merchant_scale: 商户规模。
        authorization_letter_file_id: 授权书文件 ID。
    """

    door_head_file_id: Optional[str]
    store_file_id: Optional[str]
    online_pay_file_id: Optional[str]
    merchant_scale: Optional[str]
    authorization_letter_file_id: Optional[str]


class BillSignatureParams(BaseRequest):
    """账单请求的签名参数.

    Attributes:
        pay_sig: 支付签名。
    """

    pay_sig: str = Field(min_length=1, description="支付签名")


class CreateWqfLinkResponse(BaseResponse):
    """跳转银行转账页面的响应数据.

    Attributes:
        url: 资源链接。
        expire_time: 过期时间。
    """

    url: Optional[str] = Field(None, description="资源链接")
    expire_time: Optional[str] = Field(None, description="过期时间")


class DownloadBillResponse(BaseResponse):
    """下载交易账单与资金账单的响应数据.

    Attributes:
        success_bill_url: 微信支付渠道支付成功订单下载链接，包括支付成功时间在当天的订单。
        refund_bill_url: 微信支付渠道退款单下载链接，发起退款成功在当天的退款单。
        all_bill_url: 包括微信支付渠道支付成功和退款单的下载链接。
        fund_bill_url: 微信支付渠道的资金账单下载链接。
        ended_day_avail_amt: 日终账户可提现金额。
        ended_day_frozen_amt: 日终账户待结算金额。
        ended_day_total_amt: 日终账户总金额，等于日终账户可提现金额+日终账户待结算金额。
        profit_sharing_bill_url: 分账成功订单下载链接，包括分账成功时间在当天的订单。
        profit_refund_bill_url: 分账回退单下载链接，发起分账回退成功在当天的退款单。
        bank_pay_fund_bill_url: 银行转账渠道资金帐单下载链接。协议字段为 bankpay_fund_bill_url。
    """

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
    """获取密钥AppKey的响应数据.

    Attributes:
        app_key: 现网AppKey。协议字段为 appkey。
        sandbox_app_key: 沙箱AppKey。协议字段为 sandbox_appkey。
    """

    app_key: Optional[str] = Field(None, alias="appkey", description="现网AppKey")
    sandbox_app_key: Optional[str] = Field(
        None, alias="sandbox_appkey", description="沙箱AppKey"
    )


class GetMchBalanceBalanceList(BaseResponse):
    """账户资金条目.

    Attributes:
        balance_type: 资金类型。
        amount: 金额值。
        currency: 货币类型。
    """

    balance_type: Optional[str] = Field(None, description="资金类型")
    amount: Optional[str] = Field(None, description="金额值")
    currency: Optional[str] = Field(None, description="货币类型")


class GetMchBalanceResponse(BaseResponse):
    """查询账户余额的响应数据.

    Attributes:
        balance_list: 账户资金。
    """

    balance_list: Optional[list[GetMchBalanceBalanceList]] = Field(
        None, description="账户资金"
    )


class GetMchInfoMchList(BaseResponse):
    """商户条目.

    Attributes:
        sub_mch_id: 商户号 注：有商户号不代表已开通成功，当 wxpay_status 值为 “完成” 才能使用。协议字段为 sub_mchid。
        company_name: 企业名称。
        bank_name: 开户银行。
        bank_account: 银行账号 脱敏处理，仅保留前两位和后两位，中间用 * 代替。
        wx_pay_status: 微信支付开通状态。协议字段为 wxpay_status。
        bank_transfer_status: 银行转账开通状态。
    """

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
    """获取小程序下所有商户的信息的响应数据.

    Attributes:
        mch_list: 商户列表。
        total: 总数。
    """

    mch_list: Optional[list[GetMchInfoMchList]] = Field(None, description="商户列表")
    total: Optional[int] = Field(None, description="总数")


class GetOrderAmount(BaseResponse):
    """订单金额的字段.

    Attributes:
        order_amount: 订单总金额。
        payer_amount: 用户支付金额。
        currency: 货币类型。
    """

    order_amount: Optional[int] = Field(None, description="订单总金额")
    payer_amount: Optional[int] = Field(None, description="用户支付金额")
    currency: Optional[str] = Field(None, description="货币类型")


class GetOrderResponse(BaseResponse):
    """按微信 B2B 订单号或商户订单号查询指定订单的响应数据.

    Attributes:
        app_id: 小程序ID。协议字段为 appid。
        mch_id: 微信商户号。协议字段为 mchid。
        out_trade_no: 商户订单号。
        order_id: B2b支付订单号。
        pay_status: 订单状态，长度限制[1,32]。
        pay_time: 支付完成时间。
        attach: 附加数据。
        payer_open_id: 支付者。协议字段为 payer_openid。
        amount: 订单金额。
        wx_pay_transaction_id: 微信支付订单号。协议字段为 wxpay_transaction_id。
        env: 订单环境。
        settle_status: 结算状态。
        settle_finish_time: 结算完成时间。
        platform_profit_percent: 技术服务费率。
        platform_profit_fee: 技术服务费。
        bank_type: 银行类型。
    """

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
    """金额信息.

    Attributes:
        order_amount: 订单总金额，单位为分。
        refund_amount: 退款金额，单位为分，可以做部分退款。
        currency: 货币类型，仅支持人民币"CNY"。
    """

    order_amount: Optional[int] = Field(None, description="订单总金额，单位为分")
    refund_amount: Optional[int] = Field(
        None, description="退款金额，单位为分，可以做部分退款"
    )
    currency: Optional[str] = Field(None, description='货币类型，仅支持人民币"CNY"')


class GetRefundRefundChannelInfo(BaseResponse):
    """退款渠道信息.

    Attributes:
        channel: 退款渠道。
        user_received_account: 退款入账账户。
        funds_account: 资金账户。
    """

    channel: Optional[str] = Field(None, description="退款渠道")
    user_received_account: Optional[str] = Field(None, description="退款入账账户")
    funds_account: Optional[str] = Field(None, description="资金账户")


class GetRefundResponse(BaseResponse):
    """查询退款的响应数据.

    Attributes:
        refund_id: B2b支付退款单号。
        out_refund_no: 商户退款单号。
        order_id: B2b支付订单号。
        out_trade_no: 商户订单号。
        create_time: 退款创建时间。
        refund_time: 退款成功时间。
        refund_status: 退款状态。
        refund_desc: 退款说明。
        amount: 金额信息。
        wx_pay_refund_id: 微信支付退款单号。协议字段为 wxpay_refund_id。
        reverse_sett_state: 技术服务费回退状态，枚举值： 0：技术服务费未回退 1：技术服务费回退处理中 2：技术服务费回退成功 3：无需回退技术服务费。
        reverse_sett_finish_time: 技术服务费回退完成时间，当技术服务费回退状态为成功时有返回，标准北京时间，时区为东八区，格式为yyyy-MM-dd HH:mm:ss。
        platform_profit_percent: 技术服务费率，万分比（比如 60 指的是 0.60%），当技术服务费回退状态为成功时有返回。
        reverse_sett_amt: 回退技术服务费，单位为分，当技术服务费回退状态为成功时有返回。
        refund_channel_info: 退款渠道信息，仅支付方式为微信支付且订单退款成功后返回。
        description: 退款商品描述。
    """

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
    """查询银行转账的技术服务费率的响应数据.

    Attributes:
        merchant_name: 商户名称。
        certified_charge_fee_numerator: 认证费率分子。
        uncertified_charge_fee_numerator: 未认证的费率分子。
        effect_time: 生效时间。
        expire_time: 过期时间。
    """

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
    """分账接收方账户记录.

    Attributes:
        sharing_account_type: 枚举值："PAYEE_TYPE_EXTERNAL_USER" - 外部用户。
        sharing_account: 类型为外部用户时，表示个人 openid。
        add_time: 添加时间。
        update_time: 更新时间。
        name: 类型为外部商户时，返回对应的商户名称。
    """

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
    """查询分账方的响应数据.

    Attributes:
        account_list: 包含多个RetailProfitSharingAccountInfo对象。
    """

    account_list: Optional[list[QueryProfitSharingAccountAccountList]] = Field(
        None, description="包含多个RetailProfitSharingAccountInfo对象"
    )


class QueryProfitSharingOrderResponse(BaseResponse):
    """查询分账结果的响应数据.

    Attributes:
        order_status: 分帐状态。
    """

    order_status: Optional[int] = Field(None, description="分帐状态")


class QueryProfitSharingRemainAmtResponse(BaseResponse):
    """查询分账剩余金额的响应数据.

    Attributes:
        remain_amt: 冻结金额，单位：分。
    """

    remain_amt: Optional[int] = Field(None, description="冻结金额，单位：分")


class QueryRefundProfitSharingOrderResponse(BaseResponse):
    """查询分账回退结果的响应数据.

    Attributes:
        order_status: 订单状态。
    """

    order_status: Optional[int] = Field(None, description="订单状态")


class QueryWithdrawResponse(BaseResponse):
    """查询提现状态的响应数据.

    Attributes:
        out_withdraw_no: 外部提现单号。
        withdraw_amount: 提现金额。
        status: 提现状态。
        fail_reason: 提现失败原因（仅当提现状态为 WITHDRAW_FAIL 时返回）。
    """

    out_withdraw_no: Optional[str] = Field(
        None, min_length=6, max_length=32, description="外部提现单号"
    )
    withdraw_amount: Optional[JSONNumber] = Field(None, description="提现金额")
    status: Optional[str] = Field(None, description="提现状态")
    fail_reason: Optional[str] = Field(
        None, description="提现失败原因（仅当提现状态为 WITHDRAW_FAIL 时返回）"
    )


class RefundOrderResponse(BaseResponse):
    """为指定门店订单申请退款的响应数据.

    Attributes:
        refund_id: B2b支付退款单号。
        out_refund_no: 商户退款单号。
        order_id: B2b支付订单号。
        out_trade_no: 商户订单号。
    """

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
    """汇款账户验证信息.

    Attributes:
        account_name: 账户名称。
        account_no: 账号。
        pay_amount: 支付金额。
        destination_account_number: 目的账号。
        destination_account_name: 目的账户名。
        destination_account_bank: 目的银行。
        city: 城市。
        remark: 标志。
        deadline: 截止日期。
    """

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
    """驳回原因详情条目.

    Attributes:
        param_name: 参数名称。
        reject_reason: 驳回理由。
    """

    param_name: Optional[str] = Field(None, description="参数名称")
    reject_reason: Optional[str] = Field(None, description="驳回理由")


class RetailGetMchOrderListInnerRespSubMerchantRegistrationStatus(BaseResponse):
    """申请状态的字段.

    Attributes:
        applyment_state: 二级商户进件申请状态，尚无状态时可返回空串。
        applyment_state_desc: 申请状态描述。
        sign_state: 二级商户签约状态。
        sign_url: 二级商户签约链接。
        sub_mch_id: 电商平台二级商户号。协议字段为 sub_mchid。
        account_validation: 汇款账户验证信息。
        audit_detail: 驳回原因详情。
        legal_validation_url: 法定代表人验证链接。
    """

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
    """订单关联的商户信息.

    Attributes:
        sub_merchant_registration_status: 申请状态。
    """

    sub_merchant_registration_status: Optional[
        RetailGetMchOrderListInnerRespSubMerchantRegistrationStatus
    ] = Field(None, description="申请状态")


class RetailGetMchOrderListWqfRegisterStatement(BaseResponse):
    """商户订单的微企付登记信息.

    Attributes:
        wqf_register_state: 银行转账开通状态。
        wqf_register_state_desc: 银行转账开通状态描述。
        request_no: 银行转账开通单号。
    """

    wqf_register_state: Optional[JSONNumber] = Field(
        None, description="银行转账开通状态"
    )
    wqf_register_state_desc: Optional[str] = Field(
        None, description="银行转账开通状态描述"
    )
    request_no: Optional[str] = Field(None, description="银行转账开通单号")


class RetailGetMchOrderList(BaseResponse):
    """订单条目.

    Attributes:
        status: 0-初始化 1-资料校验中 2-待账户验证 3-审核中 4-已驳回 5-待签约 6-完成 7-已冻结 8-已作废 9-完成前平台额外准备。
        inner_resp: 订单关联的商户信息。
        wqf_register_statement: 银行转账开通状态，仅开通银行转账（即 open_type = 1）时返回。
        wx_pay_rate: 微信支付技术服务费率，万分比，比如 40 指的是 0.40%。
        wqf_certified_rate: 银行转账技术服务费率，开通银行转账后返回，万分比，比如 40 指的是 0.40%。
        bind_scene_status: 与小程序关联状态 1-关联申请中 2-关联失败 3-待商户号超管同意 4-待小程序超管同意 5-关联中 6-已关联。
    """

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
    """查询商户号开通状态的响应数据.

    Attributes:
        list: 订单列表。
        total: 返回订单总数。
    """

    list: Optional[List[RetailGetMchOrderList]] = Field(None, description="订单列表")
    total: Optional[int] = Field(None, description="返回订单总数")


class RetailRegisterMchResponse(BaseResponse):
    """商户号进件的响应数据.

    Attributes:
        order_no: 进件申请单号 可用于查询进件状态。
    """

    order_no: Optional[str] = Field(None, description="进件申请单号 可用于查询进件状态")


class RetailUploadMchFileResponse(BaseResponse):
    """上传商户图片的响应数据.

    Attributes:
        file_id: 文件 id。
    """

    file_id: Optional[str] = Field(None, description="文件 id")


class UpdateWqfChargeFeeResponse(BaseResponse):
    """报名银行转账技术服务费优惠活动的响应数据.

    Attributes:
        merchant_name: 商户名称。
        certified_charge_fee_numerator: 认证费率分子。
        uncertified_charge_fee_numerator: 未认证的费率分子。
        effect_time: 生效时间。
        expire_time: 过期时间。
    """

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
    """添加分账方的请求参数.

    Attributes:
        profit_sharing_relation_type: 分账接收方关系类型。
        payee_type: 分账接收方类型。
        payee_id: 分账接收方标识。
        payee_name: 分账接收方名称（分账接收方为商户号时必填）。
    """

    profit_sharing_relation_type: str = Field(description="分账接收方关系类型。")
    payee_type: str = Field(description="分账接收方类型。")
    payee_id: str = Field(description="分账接收方标识。")
    payee_name: Optional[str] = Field(
        None, description="分账接收方名称（分账接收方为商户号时必填）。"
    )


class CloseB2BOrderRequest(BaseRequest):
    """关闭订单的请求参数.

    Attributes:
        mch_id: 调用账号的商户号。协议字段为 mchid。
        out_trade_no: 商户订单号。
        order_id: B2b支付订单号。
    """

    mch_id: str = Field(alias="mchid", description="调用账号的商户号")
    out_trade_no: Optional[str] = Field(None, description="商户订单号。")
    order_id: Optional[str] = Field(None, description="B2b支付订单号。")


class CreateProfitSharingOrderRequest(BaseRequest):
    """请求分账的请求参数.

    Attributes:
        mch_id: 子商户id。协议字段为 mchid。
        out_trade_no: 支付单 id。
        profit_fee: 分账费用。
        receiver_type: 分账接收方类型。
        receiver_account: 分账接收方账号。
    """

    mch_id: str = Field(alias="mchid", description="子商户id。")
    out_trade_no: str = Field(description="支付单 id。")
    profit_fee: int = Field(description="分账费用。")
    receiver_type: str = Field(description="分账接收方类型。")
    receiver_account: str = Field(description="分账接收方账号。")


class CreateWqfLinkRequest(BaseRequest):
    """跳转银行转账页面的请求参数.

    Attributes:
        request_no: 银行转账开通单号。
    """

    request_no: str = Field(description="银行转账开通单号。")


class DelProfitSharingAccountRequest(BaseRequest):
    """删除分账方的请求参数.

    Attributes:
        payee_type: 分账接收方类型。
        payee_id: 分账接收方标识。
    """

    payee_type: str = Field(description="分账接收方类型。")
    payee_id: str = Field(description="分账接收方标识。")


class DownloadBillRequest(BaseRequest):
    """下载交易账单与资金账单的请求参数.

    Attributes:
        mch_id: 调用账号的商户号。协议字段为 mchid。
        bill_date: 账单日期，格式:yyyymmdd。
    """

    mch_id: str = Field(alias="mchid", description="调用账号的商户号")
    bill_date: str = Field(description="账单日期，格式:yyyymmdd。")


class FinishProfitSharingOrderRequest(BaseRequest):
    """完成分账的请求参数.

    Attributes:
        mch_id: 子商户id。协议字段为 mchid。
        out_trade_no: 订单 id。
    """

    mch_id: str = Field(alias="mchid", description="子商户id。")
    out_trade_no: str = Field(description="订单 id。")


class GetAppKeyRequest(BaseRequest):
    """获取密钥AppKey的请求参数.

    Attributes:
        mch_id: 调用账号的商户号。协议字段为 mchid。
    """

    mch_id: str = Field(alias="mchid", description="调用账号的商户号")


class GetMchBalanceRequest(BaseRequest):
    """查询账户余额的请求参数.

    Attributes:
        mch_id: 调用账号的商户号。协议字段为 mchid。
    """

    mch_id: str = Field(alias="mchid", description="调用账号的商户号")


class GetOrderRequest(BaseRequest):
    """按微信 B2B 订单号或商户订单号查询指定订单的请求参数.

    Attributes:
        mch_id: 调用账号的商户号。协议字段为 mchid。
        out_trade_no: 商户订单号（6 至 32 个字符），与 order_id 二选一。
        order_id: B2B 支付订单号（1 至 32 个字符），与 out_trade_no 二选一。
    """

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
        """核对查询订单所需的标识.

        Returns:
            通过校验的 GetOrderRequest 实例。
        """
        if (self.order_id is None) == (self.out_trade_no is None):
            raise ValueError("order_id 与 out_trade_no 必须二选一")
        return self


class GetRefundRequest(BaseRequest):
    """查询退款的请求参数.

    Attributes:
        mch_id: 调用账号的商户号。协议字段为 mchid。
        out_refund_no: 商户退款单号。
        refund_id: B2b支付退款单号。
    """

    mch_id: str = Field(alias="mchid", description="调用账号的商户号")
    out_refund_no: str = Field(description="商户退款单号。")
    refund_id: Optional[str] = Field(None, description="B2b支付退款单号。")


class GetWqfChargeFeeRequest(BaseRequest):
    """查询银行转账的技术服务费率的请求参数.

    Attributes:
        sub_mch_id: 商户号。协议字段为 sub_mchid。
    """

    sub_mch_id: str = Field(alias="sub_mchid", description="商户号。")


class ManualWithdrawRequest(BaseRequest):
    """发起手动提现的请求参数.

    Attributes:
        mch_id: 调用账号的商户号。协议字段为 mchid。
        withdraw_amount: 提现金额，单位为分，金额需大于0。
        out_withdraw_no: 外部提现单号。
    """

    mch_id: str = Field(alias="mchid", description="调用账号的商户号")
    withdraw_amount: int = Field(gt=0, description="提现金额，单位为分，金额需大于0。")
    out_withdraw_no: str = Field(description="外部提现单号。")


class QueryProfitSharingAccountRequest(BaseRequest):
    """查询分账方的请求参数.

    Attributes:
        offset: 分账方数据起始位置的偏移量，默认值为0。
        limit: 返回分账方数据的最大条数，默认值为10。
    """

    offset: Optional[int] = Field(
        0, description="分账方数据起始位置的偏移量，默认值为0。"
    )
    limit: Optional[int] = Field(
        10, description="返回分账方数据的最大条数，默认值为10。"
    )


class QueryProfitSharingOrderRequest(BaseRequest):
    """查询分账结果的请求参数.

    Attributes:
        out_trade_no: 支付单 id。
        receiver_type: 分账接收方类型。
        receiver_account: 分账接收方账号。
        mch_id: 调用账号的商户号。协议字段为 mchid。
    """

    out_trade_no: str = Field(description="支付单 id。")
    receiver_type: str = Field(description="分账接收方类型。")
    receiver_account: str = Field(description="分账接收方账号。")
    mch_id: str = Field(alias="mchid", description="调用账号的商户号")


class QueryProfitSharingRemainAmtRequest(BaseRequest):
    """查询分账剩余金额的请求参数.

    Attributes:
        mch_id: 子商户id。协议字段为 mchid。
        out_trade_no: 订单 id。
    """

    mch_id: str = Field(alias="mchid", description="子商户id。")
    out_trade_no: str = Field(description="订单 id。")


class QueryRefundProfitSharingOrderRequest(BaseRequest):
    """查询分账回退结果的请求参数.

    Attributes:
        out_trade_no: 订单 id。
        out_refund_no: 退款单 id。
        mch_id: 商户号 id。协议字段为 mchid。
        payee_type: 退款分账方类型。
        payee_id: 退款分账方 id。
    """

    out_trade_no: str = Field(description="订单 id。")
    out_refund_no: str = Field(description="退款单 id。")
    mch_id: str = Field(alias="mchid", description="商户号 id。")
    payee_type: str = Field(description="退款分账方类型。")
    payee_id: str = Field(description="退款分账方 id。")


class QueryWithdrawRequest(BaseRequest):
    """查询提现状态的请求参数.

    Attributes:
        mch_id: 调用账号的商户号。协议字段为 mchid。
        out_withdraw_no: 外部提现单号。
    """

    mch_id: str = Field(alias="mchid", description="调用账号的商户号")
    out_withdraw_no: str = Field(description="外部提现单号。")


class RefundOrderRequest(BaseRequest):
    """为指定门店订单申请退款的请求参数.

    Attributes:
        mch_id: 调用账号的商户号。协议字段为 mchid。
        out_trade_no: 商户订单号。
        order_id: B2b支付订单号。
        out_refund_no: 商户退款单号。
        refund_amount: 退款金额。
        refund_from: 退款来源，枚举值 1：人工客服退款 2：用户自己退款 3：其他。
        refund_reason: 退款原因：0 暂无描述，1 产品问题，2 售后问题，3 用户意愿，4 价格问题，5 其他。
        description: 退款商品描述。
    """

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
    """请求分账回退的请求参数.

    Attributes:
        out_trade_no: 订单 id。
        out_refund_no: 退款单 id。
        payee_type: 退款分账方类型。
        payee_id: 退款分账方 id。
        mch_id: 商户号 id。协议字段为 mchid。
        refund_amt: 退款金额。
    """

    out_trade_no: str = Field(description="订单 id。")
    out_refund_no: str = Field(description="退款单 id。")
    payee_type: str = Field(description="退款分账方类型。")
    payee_id: str = Field(description="退款分账方 id。")
    mch_id: str = Field(alias="mchid", description="商户号 id。")
    refund_amt: int = Field(description="退款金额。")


class RegisterOnlyWqfRequest(BaseRequest):
    """申请开通银行转账的请求参数.

    Attributes:
        out_registration_id: 订单号，原有进件订单号。
    """

    out_registration_id: str = Field(description="订单号，原有进件订单号。")


class RetailGetMchOrderRequest(BaseRequest):
    """查询商户号开通状态的请求参数.

    Attributes:
        out_registration_id: 订单号，某个特定的进件订单号（不填则表示拉出当前小程序的所有进件单）。
        page_index: 分页拉取偏移。
        page_size: 分页拉取总量限制。
    """

    out_registration_id: Optional[str] = Field(
        None,
        description="订单号，某个特定的进件订单号（不填则表示拉出当前小程序的所有进件单）。",
    )
    page_index: Optional[int] = Field(None, description="分页拉取偏移。")
    page_size: Optional[int] = Field(None, description="分页拉取总量限制。")


class RetailRegisterMchRequest(BaseRequest):
    """商户号进件的请求参数.

    Attributes:
        id_doc_type_num: 法人证件类型：0 或 1 大陆身份证，2 护照，3 香港居民来往内地通行证，4 澳门居民来往内地通行证，5 台湾居民来往大陆通行证。仅 open_type=0 另支持 6 外国人居留证、7 港澳居民证、8 台湾居民证。
        id_card_info: 经营者/法人身份证信息。
        id_doc_info: 经营者/法人其他类型证件信息。
        account_info: 结算银行账户。
        contact_info: 超级管理员信息。
        business_license: 营业执照。
        merchant_short_name: 商户名缩写。协议字段为 merchant_shortname。
        organization_type: 主体类型。
        qualification: 行业特殊资质资料。
        business_addition_desc: 补充说明。
        business_addition_pics: 补充材料 材料图片id可通过上传商户图片API获取获取。
        open_type: 开通支付方式。
        ext_register_info: 补充信息。
        client_ip: 商户 ip 地址。
        launch_poll_task: 是否启动轮询任务。
        ignore_same_entity: 是否忽略同主体校验。
    """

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
    """上传商户图片的请求参数.

    Attributes:
        file_name: 文件名。
        file: 文件二进制流的 Base64 编码。
    """

    file_name: str = Field(description="文件名。")
    file: str = Field(description="文件二进制流的 Base64 编码。")


class SetAutoWithdrawRequest(BaseRequest):
    """发起微信支付自动提现的请求参数.

    Attributes:
        mch_id: 调用账号的商户号。协议字段为 mchid。
        status: 自动提现状态。
        retain_amt: 留存额。
    """

    mch_id: str = Field(alias="mchid", description="调用账号的商户号")
    status: Optional[int] = Field(None, description="自动提现状态。")
    retain_amt: Optional[int] = Field(None, description="留存额。")


class SetMchProfitRateRequest(BaseRequest):
    """报名微信支付技术服务费优惠活动的请求参数.

    Attributes:
        sub_mch_id: 商户号。协议字段为 sub_mchid。
        profit_rate: 费率 万分比，比如 40 指的是 0.40%。
    """

    sub_mch_id: str = Field(alias="sub_mchid", description="商户号。")
    profit_rate: int = Field(description="费率 万分比，比如 40 指的是 0.40%。")


class UpdateWqfChargeFeeRequest(BaseRequest):
    """报名银行转账技术服务费优惠活动的请求参数.

    Attributes:
        sub_mch_id: 商户号。协议字段为 sub_mchid。
        certified_charge_fee_numerator: 认证费率分子 认证门店的费率分子，分母统一为10000，certified_charge_fee_numerator 取值范围应该大于等于22，小于等于40。
    """

    sub_mch_id: str = Field(alias="sub_mchid", description="商户号。")
    certified_charge_fee_numerator: int = Field(
        ge=22,
        le=40,
        description="认证费率分子 认证门店的费率分子，分母统一为10000，certified_charge_fee_numerator 取值范围应该大于等于22，小于等于40。",
    )
