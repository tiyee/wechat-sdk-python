"""公众号财政票据的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse
from .auth import (
    GetTicketResponse as GetTicketResponse,
)
from .auth import (
    InvoiceBizGetAuthDataResponse as InvoiceBizGetAuthDataResponse,
)
from .platform import (
    InvoicePlatformGetPdfResponse as InvoicePlatformGetPdfResponse,
)
from .platform import (
    InvoicePlatformSetPdfResponse as InvoicePlatformSetPdfResponse,
)
from .platform import (
    SetInvoiceUrlResponse as SetInvoiceUrlResponse,
)


class BaseInfoFields(RequestFields, total=False):
    """财政电子票据信息.

    Attributes:
        logo_url: 标志图片地址。
    """

    logo_url: Optional[str]


class UserCardFields(RequestFields, total=False):
    """用户持有的卡券.

    Attributes:
        fee: 费用。
        title: 标题。
        billing_time: 开票时间。
        billing_no: 发票号码。
        billing_code: 开票代码。
        s_pdf_media_id: 发票 PDF 素材 ID。
    """

    fee: Optional[int]
    title: Optional[str]
    billing_time: Optional[int]
    billing_no: Optional[str]
    billing_code: Optional[str]
    s_pdf_media_id: Optional[str]


class CardExtFields(RequestFields, total=False):
    """财政电子票据具体内容.

    Attributes:
        user_card: 用户卡片。
    """

    user_card: Optional[UserCardFields]


class NoTaxInvoiceCreateCardResponse(BaseResponse):
    """为执收单位创建财政电子票据模板的响应数据.

    Attributes:
        card_id: 票据card_id。
    """

    card_id: Optional[str] = Field(None, description="票据card_id")


class NoTaxInvoiceGetAuthUrlResponse(BaseResponse):
    """获取供用户授权领取财政电子票据的页面链接的响应数据.

    Attributes:
        auth_url: 授权链接。
        expire_time: 过期时间，单位为秒，授权链接会在一段时间之后过期。
    """

    auth_url: Optional[str] = Field(None, description="授权链接")
    expire_time: Optional[int] = Field(
        None, description="过期时间，单位为秒，授权链接会在一段时间之后过期"
    )


class NoTaxInvoiceInsertResponse(BaseResponse):
    """将指定订单的财政电子票据放入已授权用户的微信卡包的响应数据.

    Attributes:
        code: 财政电子票据code。
        open_id: 用户标识，即领取到财政电子票据的openid。
    """

    code: Optional[str] = Field(None, description="财政电子票据code")
    open_id: Optional[str] = Field(
        None, alias="openid", description="用户标识，即领取到财政电子票据的openid"
    )


class NoTaxInvoiceCreateCardInvoiceInfoRequest(BaseRequest):
    """为执收单位创建财政电子票据模板的请求参数.

    Attributes:
        base_info: 财政电子票据信息。
        payee: 收款方（开票方）全称，显示在财政电子票据详情内。
    """

    base_info: RequestObject[BaseInfoFields] = Field(description="财政电子票据信息。")
    payee: str = Field(description="收款方（开票方）全称，显示在财政电子票据详情内。")


class NoTaxInvoiceCreateCardRequest(BaseRequest):
    """为执收单位创建财政电子票据模板的请求参数.

    Attributes:
        invoice_info: 包含基础信息和收款方的发票信息。
    """

    invoice_info: NoTaxInvoiceCreateCardInvoiceInfoRequest = Field(
        description="包含基础信息和收款方的发票信息"
    )


class NoTaxInvoiceGetAuthUrlRequest(BaseRequest):
    """获取供用户授权领取财政电子票据的页面链接的请求参数.

    Attributes:
        sp_app_id: 财政局id，需要找财政局提供。协议字段为 s_pappid。
        order_id: 订单id。
        money: 订单金额，以分为单位。
        timestamp: 时间戳。
        source: 开票来源，web：公众号开票，app：app开票。
        redirect_url: 授权成功后跳转页面。
        ticket: Api_ticket，参考获取api_ticket接口获取。
    """

    sp_app_id: str = Field(alias="s_pappid", description="财政局id，需要找财政局提供。")
    order_id: str = Field(description="订单id。")
    money: int = Field(description="订单金额，以分为单位。")
    timestamp: int = Field(description="时间戳。")
    source: str = Field(description="开票来源，web：公众号开票，app：app开票。")
    redirect_url: Optional[str] = Field(None, description="授权成功后跳转页面。")
    ticket: str = Field(description="Api_ticket，参考获取api_ticket接口获取。")


class NoTaxInvoiceInsertRequest(BaseRequest):
    """将指定订单的财政电子票据放入已授权用户的微信卡包的请求参数.

    Attributes:
        order_id: 财政电子票据order_id。
        card_id: 财政电子票据card_id。
        app_id: 该订单号授权时使用的appid，一般为执收单位appid。
        card_ext: 财政电子票据具体内容。
    """

    order_id: str = Field(description="财政电子票据order_id。")
    card_id: str = Field(description="财政电子票据card_id。")
    app_id: str = Field(
        alias="appid", description="该订单号授权时使用的appid，一般为执收单位appid。"
    )
    card_ext: RequestObject[CardExtFields] = Field(description="财政电子票据具体内容。")
