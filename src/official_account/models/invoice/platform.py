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
    name: Optional[str]
    num: Optional[JSONNumber]
    unit: Optional[str]
    price: Optional[JSONNumber]


class InvoiceUserDataFields(RequestFields, total=False):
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
    invoice_user_data: Optional[InvoiceUserDataFields]


class CardExtFields(RequestFields, total=False):
    nonce_str: Optional[str]
    user_card: Optional[UserCardFields]


class BaseInfoFields(RequestFields, total=False):
    logo_url: Optional[str]
    title: Optional[str]
    custom_url_name: Optional[str]
    custom_url: Optional[str]
    custom_url_sub_title: Optional[str]
    promotion_url_name: Optional[str]
    promotion_url: Optional[str]
    promotion_url_sub_title: Optional[str]


class InvoiceInfoFields(RequestFields, total=False):
    base_info: Optional[BaseInfoFields]
    payee: Optional[str]
    type: Optional[str]


class InvoicePlatformGetPdfResponse(BaseResponse):
    pdf_url: Optional[str] = Field(None, description="pdf 的 url ，两个小时有效期")
    pdf_url_expire_time: Optional[int] = Field(
        None, description="pdf_url 过期时间， 7200 秒"
    )


class InvoicePlatformSetPdfResponse(BaseResponse):
    s_media_id: Optional[str] = Field(None, description="64位整数")


class SetInvoiceUrlResponse(BaseResponse):
    invoice_url: Optional[str] = Field(None, description="该开票平台专用的授权链接")


class InsertInvoiceResponse(BaseResponse):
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
    card_id: Optional[str] = Field(
        None,
        description="当错误码为 0 时，返回发票卡券模板的编号，用于后续该商户发票生成后，作为必填参数在调用插卡接口时传入",
    )


class InvoiceKpUpdataInvoiceStatusRequest(BaseRequest):
    card_id: str = Field(description="发票 id。")
    code: str = Field(description="发票 code。")
    reimburse_status: str = Field(description="发票报销状态。")


class InvoicePlatformGetPdfRequest(BaseRequest):
    action: str = Field(description="填“get_url”。")
    s_media_id: str = Field(description="发票s_media_id。")


class InsertInvoiceRequest(BaseRequest):
    order_id: str = Field(description="发票order_id，既商户给用户授权开票的订单号。")
    card_id: str = Field(description="发票card_id。")
    app_id: str = Field(
        alias="appid", description="该订单号授权时使用的appid，一般为商户appid。"
    )
    card_ext: RequestObject[CardExtFields] = Field(description="发票具体内容。")


class InvoicePlatformCreateCardRequest(BaseRequest):
    invoice_info: RequestObject[InvoiceInfoFields] = Field(description="发票模板对象。")
