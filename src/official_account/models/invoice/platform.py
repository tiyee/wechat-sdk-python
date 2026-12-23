"""公众号发票开票平台的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class InfoFields(RequestFields, total=False):
    """业务详情.

    Attributes:
        name: 名称。
        num: 数量。
        unit: 计量单位。
        price: 价格。
    """

    name: Optional[str]
    num: Optional[JSONNumber]
    unit: Optional[str]
    price: Optional[JSONNumber]


class InvoiceUserDataFields(RequestFields, total=False):
    """开票用户的抬头和联系方式.

    Attributes:
        fee: 费用。
        title: 标题。
        billing_time: 开票时间。
        billing_no: 发票号码。
        billing_code: 开票代码。
        info: 信息。
        fee_without_tax: 不含税金额。
        tax: 税额。
        s_pdf_media_id: 发票 PDF 素材 ID。
        s_trip_pdf_media_id: 行程单 PDF 素材 ID。
        check_code: 校验码。
        buyer_number: 购买方识别号。
        buyer_address_and_phone: 购买方地址及电话。
        buyer_bank_account: 购买方银行账户。
        seller_number: 销售方识别号。
        seller_address_and_phone: 销售方地址及电话。
        seller_bank_account: 销售方银行账户。
        remarks: 备注说明。
        cashier: 收银员。
        maker: 开票人。
    """

    fee: Optional[JSONNumber]
    title: Optional[str]
    billing_time: Optional[JSONNumber]
    billing_no: Optional[str]
    billing_code: Optional[str]
    info: Optional[list[InfoFields]]
    fee_without_tax: Optional[JSONNumber]
    tax: Optional[JSONNumber]
    s_pdf_media_id: Optional[str]
    s_trip_pdf_media_id: Optional[str]
    check_code: Optional[str]
    buyer_number: Optional[str]
    buyer_address_and_phone: Optional[str]
    buyer_bank_account: Optional[str]
    seller_number: Optional[str]
    seller_address_and_phone: Optional[str]
    seller_bank_account: Optional[str]
    remarks: Optional[str]
    cashier: Optional[str]
    maker: Optional[str]


class UserCardFields(RequestFields, total=False):
    """用户持有的卡券.

    Attributes:
        invoice_user_data: 开票用户信息。
    """

    invoice_user_data: Optional[InvoiceUserDataFields]


class CardExtFields(RequestFields, total=False):
    """发票具体内容.

    Attributes:
        nonce_str: 随机串。
        user_card: 用户卡片。
    """

    nonce_str: Optional[str]
    user_card: Optional[UserCardFields]


class BaseInfoFields(RequestFields, total=False):
    """基本信息.

    Attributes:
        logo_url: 标志图片地址。
        title: 标题。
        custom_url_name: 自定义链接名称。
        custom_url: 自定义链接。
        custom_url_sub_title: 自定义链接副标题。
        promotion_url_name: 推广链接名称。
        promotion_url: 推广链接。
        promotion_url_sub_title: 推广链接副标题。
    """

    logo_url: Optional[str]
    title: Optional[str]
    custom_url_name: Optional[str]
    custom_url: Optional[str]
    custom_url_sub_title: Optional[str]
    promotion_url_name: Optional[str]
    promotion_url: Optional[str]
    promotion_url_sub_title: Optional[str]


class InvoiceInfoFields(RequestFields, total=False):
    """发票模板对象的字段.

    Attributes:
        base_info: 基本信息。
        payee: 收款方。
        type: 发票类型。
    """

    base_info: Optional[BaseInfoFields]
    payee: Optional[str]
    type: Optional[str]


class InvoicePlatformGetPdfResponse(BaseResponse):
    """通过文件标识查询已上传的发票或消费凭证 PDF的响应数据.

    Attributes:
        pdf_url: pdf 的 url ，两个小时有效期。
        pdf_url_expire_time: pdf_url 过期时间， 7200 秒。
    """

    pdf_url: Optional[str] = Field(None, description="pdf 的 url ，两个小时有效期")
    pdf_url_expire_time: Optional[int] = Field(
        None, description="pdf_url 过期时间， 7200 秒"
    )


class InvoicePlatformSetPdfResponse(BaseResponse):
    """上传发票或消费凭证 PDF，获取关联卡券所需的文件标识的响应数据.

    Attributes:
        s_media_id: 64位整数。
    """

    s_media_id: Optional[str] = Field(None, description="64位整数")


class SetInvoiceUrlResponse(BaseResponse):
    """获取包含开票平台识别码的专属预开票链接的响应数据.

    Attributes:
        invoice_url: 该开票平台专用的授权链接。
    """

    invoice_url: Optional[str] = Field(None, description="该开票平台专用的授权链接")


class InsertInvoiceResponse(BaseResponse):
    """将用户已授权的电子发票以卡券形式放入微信卡包的响应数据.

    Attributes:
        code: 发票code。
        open_id: 获得发票用户的openid。
        union_id: 只有在用户将公众号绑定到微信开放平台账号后，才会出现该字段。协议字段为 unionid。
    """

    code: Optional[str] = Field(None, description="发票code")
    open_id: Optional[str] = Field(
        None, alias="openid", description="获得发票用户的openid"
    )
    union_id: Optional[str] = Field(
        None,
        alias="unionid",
        description="只有在用户将公众号绑定到微信开放平台账号后，才会出现该字段",
    )


class InvoicePlatformCreateCardResponse(BaseResponse):
    """为商户创建发票卡券模板，供后续开票使用的响应数据.

    Attributes:
        card_id: 当错误码为 0 时，返回发票卡券模板的编号，用于后续该商户发票生成后，作为必填参数在调用插卡接口时传入。
    """

    card_id: Optional[str] = Field(
        None,
        description="当错误码为 0 时，返回发票卡券模板的编号，用于后续该商户发票生成后，作为必填参数在调用插卡接口时传入",
    )


class InvoiceKpUpdataInvoiceStatusRequest(BaseRequest):
    """更新用户卡包中发票卡券的状态的请求参数.

    Attributes:
        card_id: 发票 id。
        code: 发票 code。
        reimburse_status: 发票报销状态。
    """

    card_id: str = Field(description="发票 id。")
    code: str = Field(description="发票 code。")
    reimburse_status: str = Field(description="发票报销状态。")


class InvoicePlatformGetPdfRequest(BaseRequest):
    """通过文件标识查询已上传的发票或消费凭证 PDF的请求参数.

    Attributes:
        action: 填“get_url”。
        s_media_id: 发票s_media_id。
    """

    action: str = Field(description="填“get_url”。")
    s_media_id: str = Field(description="发票s_media_id。")


class InsertInvoiceRequest(BaseRequest):
    """将用户已授权的电子发票以卡券形式放入微信卡包的请求参数.

    Attributes:
        order_id: 发票order_id，既商户给用户授权开票的订单号。
        card_id: 发票card_id。
        app_id: 该订单号授权时使用的appid，一般为商户appid。
        card_ext: 发票具体内容。
    """

    order_id: str = Field(description="发票order_id，既商户给用户授权开票的订单号。")
    card_id: str = Field(description="发票card_id。")
    app_id: str = Field(
        alias="appid", description="该订单号授权时使用的appid，一般为商户appid。"
    )
    card_ext: RequestObject[CardExtFields] = Field(description="发票具体内容。")


class InvoicePlatformCreateCardRequest(BaseRequest):
    """为商户创建发票卡券模板，供后续开票使用的请求参数.

    Attributes:
        invoice_info: 发票模板对象。
    """

    invoice_info: RequestObject[InvoiceInfoFields] = Field(description="发票模板对象。")
