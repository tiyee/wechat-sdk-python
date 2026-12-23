"""公众号发票授权的数据模型."""

from typing import Literal, Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class CustomFieldFields(RequestFields, total=False):
    """自定义开票字段.

    Attributes:
        key: 字段键名。
        is_require: 是否必填。
        notice: 通知内容。
    """

    key: Optional[str]
    is_require: Optional[JSONNumber]
    notice: Optional[str]


class UserFieldFields(RequestFields, total=False):
    """用户填写的开票字段.

    Attributes:
        show_title: 是否显示标题。
        show_phone: 是否显示电话。
        show_email: 是否显示邮箱。
        require_phone: 是否要求电话号码。
        require_email: 是否要求邮箱。
        custom_field: 自定义字段。
    """

    show_title: Optional[JSONNumber]
    show_phone: Optional[JSONNumber]
    show_email: Optional[JSONNumber]
    require_phone: Optional[JSONNumber]
    require_email: Optional[JSONNumber]
    custom_field: Optional[list[CustomFieldFields]]


class BizFieldFields(RequestFields, total=False):
    """商家填写的开票字段.

    Attributes:
        show_title: 是否显示标题。
        show_tax_no: 是否显示税号。
        show_addr: 是否显示地址。
        show_phone: 是否显示电话。
        show_bank_type: 是否显示开户行。
        show_bank_no: 是否显示银行账号。
        require_tax_no: 是否要求税号。
        require_addr: 是否要求地址。
        require_phone: 是否要求电话号码。
        require_bank_type: 是否要求开户行。
        require_bank_no: 是否要求银行账号。
        custom_field: 自定义字段。
    """

    show_title: Optional[JSONNumber]
    show_tax_no: Optional[JSONNumber]
    show_addr: Optional[JSONNumber]
    show_phone: Optional[JSONNumber]
    show_bank_type: Optional[JSONNumber]
    show_bank_no: Optional[JSONNumber]
    require_tax_no: Optional[JSONNumber]
    require_addr: Optional[JSONNumber]
    require_phone: Optional[JSONNumber]
    require_bank_type: Optional[JSONNumber]
    require_bank_no: Optional[JSONNumber]
    custom_field: Optional[list[CustomFieldFields]]


class AuthFieldFields(RequestFields, total=False):
    """授权页字段.

    Attributes:
        user_field: 用户字段。
        biz_field: 业务字段。
    """

    user_field: Optional[UserFieldFields]
    biz_field: Optional[BizFieldFields]


class PayMchInfoFields(RequestFields, total=False):
    """微信商户号与开票平台关系信息.

    Attributes:
        mchid: 商户号。
        s_pappid: 服务商关联应用 ID。
    """

    mchid: Optional[str]
    s_pappid: Optional[str]


class ContactFields(RequestFields, total=False):
    """设置联系方式的字段.

    Attributes:
        time_out: 超时时间。
        phone: 联系电话。
    """

    time_out: Optional[JSONNumber]
    phone: Optional[str]


class GetTicketParams(BaseRequest):
    """获取微信卡券签名所需的临时票据，用于发票授权的查询参数.

    Attributes:
        type: ticket 类型，jsapi 为 js-sdk 凭证。
    """

    type: Literal["jsapi", "wx_card"] = Field(
        "wx_card", description="ticket 类型，jsapi 为 js-sdk 凭证"
    )


class InvoiceBizSetAttrParams(BaseRequest):
    """查询或设置开票授权页和商户信息的查询参数.

    Attributes:
        action: 接口功能类型，需填写允许的 action，当为 get_auth_field、get_pay_mch 时，请求体为空（传JSON格式{}）。
    """

    action: str = Field(
        description="接口功能类型，需填写允许的 action，当为 get_auth_field、get_pay_mch 时，请求体为空（传JSON格式{}）"
    )


class GetTicketResponse(BaseResponse):
    """获取微信卡券签名所需的临时票据，用于发票授权的响应数据.

    Attributes:
        ticket: 临时票据。
        expires_in: 有效期（秒）。
    """

    ticket: Optional[str] = Field(None, description="临时票据")
    expires_in: Optional[JSONNumber] = Field(None, description="有效期（秒）")


class InvoiceBizGetAuthDataResponse(BaseResponse):
    """查询用户是否已为指定订单授权开票的响应数据.

    Attributes:
        invoice_status: 发票状态。
        auth_time: 授权时间戳。
    """

    invoice_status: Optional[str] = Field(None, description="发票状态")
    auth_time: Optional[int] = Field(None, description="授权时间戳")


class InvoiceBizGetAuthUrlResponse(BaseResponse):
    """根据订单和开票平台信息获取用户开票授权页链接的响应数据.

    Attributes:
        auth_url: 授权链接。
        app_id: source为wxa时才有。协议字段为 appid。
    """

    auth_url: Optional[str] = Field(None, description="授权链接")
    app_id: Optional[str] = Field(None, alias="appid", description="source为wxa时才有")


class InvoiceBizSetAttrAuthFieldUserFieldCustomField(BaseResponse):
    """自定义字段条目.

    Attributes:
        key: 字段名。
        is_require: 0：否，1：是， 默认为0。
        notice: 提示文案。
    """

    key: Optional[str] = Field(None, description="字段名")
    is_require: Optional[JSONNumber] = Field(None, description="0：否，1：是， 默认为0")
    notice: Optional[str] = Field(None, description="提示文案")


class InvoiceBizSetAttrAuthFieldUserField(BaseResponse):
    """授权页个人发票字段.

    Attributes:
        show_title: 是否填写抬头，0为否，1为是。
        show_phone: 是否填写电话号码，0为否，1为是。
        show_email: 是否填写邮箱，0为否，1为是。
        require_phone: 电话号码是否必填,0为否，1为是（仅 get_auth_field返回）。
        require_email: 邮箱是否必填，0位否，1为是（仅 get_auth_field返回）。
        custom_field: 自定义字段。
    """

    show_title: Optional[JSONNumber] = Field(
        None, description="是否填写抬头，0为否，1为是"
    )
    show_phone: Optional[JSONNumber] = Field(
        None, description="是否填写电话号码，0为否，1为是"
    )
    show_email: Optional[JSONNumber] = Field(
        None, description="是否填写邮箱，0为否，1为是"
    )
    require_phone: Optional[JSONNumber] = Field(
        None, description="电话号码是否必填,0为否，1为是（仅 get_auth_field返回）"
    )
    require_email: Optional[JSONNumber] = Field(
        None, description="邮箱是否必填，0位否，1为是（仅 get_auth_field返回）"
    )
    custom_field: Optional[list[InvoiceBizSetAttrAuthFieldUserFieldCustomField]] = (
        Field(None, description="自定义字段")
    )


class InvoiceBizSetAttrAuthFieldBizField(BaseResponse):
    """授权页单位发票字段.

    Attributes:
        show_title: 是否填写抬头，0为否，1为是。
        show_tax_no: 是否填写税号，0为否，1为是。
        show_addr: 是否填写单位地址，0为否，1为是。
        show_phone: 是否填写电话号码，0为否，1为是。
        show_bank_type: 是否填写开户银行，0为否，1为是。
        show_bank_no: 是否填写银行账号，0为否，1为是。
        require_tax_no: 税号是否必填，0为否，1为是（仅 get_auth_field返回）。
        require_addr: 单位地址是否必填，0为否，1为是（仅 get_auth_field返回）。
        require_phone: 电话号码是否必填，0为否，1为是（仅 get_auth_field返回）。
        require_bank_type: 开户行是否必填，0为否，1为是（仅 get_auth_field返回）。
        require_bank_no: 银行账号是否必填，0为否，1为是（仅 get_auth_field返回）。
        custom_field: 自定义字段。
    """

    show_title: Optional[JSONNumber] = Field(
        None, description="是否填写抬头，0为否，1为是"
    )
    show_tax_no: Optional[JSONNumber] = Field(
        None, description="是否填写税号，0为否，1为是"
    )
    show_addr: Optional[JSONNumber] = Field(
        None, description="是否填写单位地址，0为否，1为是"
    )
    show_phone: Optional[JSONNumber] = Field(
        None, description="是否填写电话号码，0为否，1为是"
    )
    show_bank_type: Optional[int] = Field(
        None, description="是否填写开户银行，0为否，1为是"
    )
    show_bank_no: Optional[JSONNumber] = Field(
        None, description="是否填写银行账号，0为否，1为是"
    )
    require_tax_no: Optional[JSONNumber] = Field(
        None, description="税号是否必填，0为否，1为是（仅 get_auth_field返回）"
    )
    require_addr: Optional[JSONNumber] = Field(
        None, description="单位地址是否必填，0为否，1为是（仅 get_auth_field返回）"
    )
    require_phone: Optional[JSONNumber] = Field(
        None, description="电话号码是否必填，0为否，1为是（仅 get_auth_field返回）"
    )
    require_bank_type: Optional[int] = Field(
        None, description="开户行是否必填，0为否，1为是（仅 get_auth_field返回）"
    )
    require_bank_no: Optional[JSONNumber] = Field(
        None, description="银行账号是否必填，0为否，1为是（仅 get_auth_field返回）"
    )
    custom_field: Optional[list[InvoiceBizSetAttrAuthFieldUserFieldCustomField]] = (
        Field(None, description="自定义字段")
    )


class InvoiceBizSetAttrAuthField(BaseResponse):
    """发票授权页的字段配置.

    Attributes:
        user_field: 授权页个人发票字段。
        biz_field: 授权页单位发票字段。
    """

    user_field: Optional[InvoiceBizSetAttrAuthFieldUserField] = Field(
        None, description="授权页个人发票字段"
    )
    biz_field: Optional[InvoiceBizSetAttrAuthFieldBizField] = Field(
        None, description="授权页单位发票字段"
    )


class InvoiceBizSetAttrPayMchInfo(BaseResponse):
    """微信商户号与开票平台关系信息.

    Attributes:
        mch_id: 微信支付商户号。协议字段为 mchid。
        sp_app_id: 为该商户提供开票服务的开票平台 id ，由开票平台提供给商户。协议字段为 s_pappid。
    """

    mch_id: Optional[str] = Field(None, alias="mchid", description="微信支付商户号")
    sp_app_id: Optional[str] = Field(
        None,
        alias="s_pappid",
        description="为该商户提供开票服务的开票平台 id ，由开票平台提供给商户",
    )


class InvoiceBizSetAttrContact(BaseResponse):
    """联系方式信息.

    Attributes:
        time_out: 开票超时时间。
        phone: 联系电话。
    """

    time_out: Optional[int] = Field(None, description="开票超时时间")
    phone: Optional[str] = Field(None, description="联系电话")


class InvoiceBizSetAttrResponse(BaseResponse):
    """查询或设置开票授权页和商户信息的响应数据.

    Attributes:
        auth_field: 授权页字段（set_auth_field、get_auth_field返回）。
        pay_mch_info: 微信商户号与开票平台关系信息（get_pay_mch返回）。协议字段为 paymch_info。
        contact: 联系方式信息(get_contact返回）)。
    """

    auth_field: Optional[InvoiceBizSetAttrAuthField] = Field(
        None, description="授权页字段（set_auth_field、get_auth_field返回）"
    )
    pay_mch_info: Optional[InvoiceBizSetAttrPayMchInfo] = Field(
        None,
        alias="paymch_info",
        description="微信商户号与开票平台关系信息（get_pay_mch返回）",
    )
    contact: Optional[InvoiceBizSetAttrContact] = Field(
        None, description="联系方式信息(get_contact返回）"
    )


class InvoiceBizGetAuthDataRequest(BaseRequest):
    """查询用户是否已为指定订单授权开票的请求参数.

    Attributes:
        order_id: 订单order_id。
        sp_app_id: 财政局id。协议字段为 s_pappid。
    """

    order_id: str = Field(description="订单order_id。")
    sp_app_id: str = Field(alias="s_pappid", description="财政局id。")


class InvoiceBizRejectInsertRequest(BaseRequest):
    """拒绝指定订单的开票请求并告知用户原因的请求参数.

    Attributes:
        sp_app_id: 开票平台在微信上的标识，由开票平台告知商户。协议字段为 s_pappid。
        order_id: 订单 id。
        reason: 商家解释拒绝开票的原因，如重复开票，抬头无效、已退货无法开票等。
        url: 跳转链接，引导用户进行下一步处理，如重新发起开票、重新填写抬头、展示订单情况等。
    """

    sp_app_id: str = Field(
        alias="s_pappid", description="开票平台在微信上的标识，由开票平台告知商户。"
    )
    order_id: str = Field(description="订单 id。")
    reason: str = Field(
        description="商家解释拒绝开票的原因，如重复开票，抬头无效、已退货无法开票等。"
    )
    url: Optional[str] = Field(
        None,
        description="跳转链接，引导用户进行下一步处理，如重新发起开票、重新填写抬头、展示订单情况等。",
    )


class InvoiceBizGetAuthUrlRequest(BaseRequest):
    """根据订单和开票平台信息获取用户开票授权页链接的请求参数.

    Attributes:
        sp_app_id: 开票平台在微信的标识号，商户需要找开票平台提供。协议字段为 s_pappid。
        order_id: 订单id，在商户内单笔开票请求的唯一识别号。
        money: 订单金额，以分为单位。
        timestamp: 时间戳。
        source: 开票来源，app：app开票，web：微信h5开票，wxa：小程序开发票，wap：普通网页开票。
        redirect_url: 授权成功后跳转页面。
        ticket: 授权页ticket。
        type: 授权类型，0：开票授权，1：填写字段开票授权，2：领票授权。
    """

    sp_app_id: str = Field(
        alias="s_pappid", description="开票平台在微信的标识号，商户需要找开票平台提供。"
    )
    order_id: str = Field(description="订单id，在商户内单笔开票请求的唯一识别号。")
    money: int = Field(description="订单金额，以分为单位。")
    timestamp: int = Field(description="时间戳。")
    source: str = Field(
        description="开票来源，app：app开票，web：微信h5开票，wxa：小程序开发票，wap：普通网页开票。"
    )
    redirect_url: Optional[str] = Field(None, description="授权成功后跳转页面。")
    ticket: str = Field(description="授权页ticket。")
    type: int = Field(
        description="授权类型，0：开票授权，1：填写字段开票授权，2：领票授权。"
    )


class InvoiceBizSetAttrRequest(BaseRequest):
    """查询或设置开票授权页和商户信息的请求参数.

    Attributes:
        auth_field: 授权页字段（set_auth_field使用）。
        pay_mch_info: 微信商户号与开票平台关系信息（set_pay_mch使用）。协议字段为 paymch_info。
        contact: 设置联系方式（set_contact）时提交的联系信息。
    """

    auth_field: Optional[RequestObject[AuthFieldFields]] = Field(
        None, description="授权页字段（set_auth_field使用）。"
    )
    pay_mch_info: Optional[RequestObject[PayMchInfoFields]] = Field(
        None,
        alias="paymch_info",
        description="微信商户号与开票平台关系信息（set_pay_mch使用）。",
    )
    contact: Optional[RequestObject[ContactFields]] = Field(
        None, description="设置联系方式（set_contact）时提交的联系信息。"
    )
