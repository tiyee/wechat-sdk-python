from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONObject
from wechat_sdk.core.models import StatusResponse as StatusResponse
from wechat_sdk.official_account.models.invoice.auth import (
    GetTicketResponse as GetTicketResponse,
)
from wechat_sdk.official_account.models.invoice.auth import (
    InvoiceBizGetAuthDataResponse as InvoiceBizGetAuthDataResponse,
)
from wechat_sdk.official_account.models.invoice.platform import (
    InvoicePlatformGetPdfResponse as InvoicePlatformGetPdfResponse,
)
from wechat_sdk.official_account.models.invoice.platform import (
    InvoicePlatformSetPdfResponse as InvoicePlatformSetPdfResponse,
)
from wechat_sdk.official_account.models.invoice.platform import (
    SetInvoiceUrlResponse as SetInvoiceUrlResponse,
)


class NoTaxInvoiceCreateCardResponse(BaseResponse):
    card_id: Optional[str] = Field(None, description="票据card_id")


class NoTaxInvoiceGetAuthUrlResponse(BaseResponse):
    auth_url: Optional[str] = Field(None, description="授权链接")
    expire_time: Optional[int] = Field(
        None, description="过期时间，单位为秒，授权链接会在一段时间之后过期"
    )


class NoTaxInvoiceInsertResponse(BaseResponse):
    code: Optional[str] = Field(None, description="财政电子票据code")
    open_id: Optional[str] = Field(
        None, alias="openid", description="用户标识，即领取到财政电子票据的openid"
    )


class NoTaxInvoiceCreateCardInvoiceInfoRequest(BaseRequest):
    base_info: JSONObject = Field(description="财政电子票据信息。")
    payee: str = Field(description="收款方（开票方）全称，显示在财政电子票据详情内。")


class NoTaxInvoiceCreateCardRequest(BaseRequest):
    invoice_info: NoTaxInvoiceCreateCardInvoiceInfoRequest = Field(
        description="包含基础信息和收款方的发票信息"
    )


class NoTaxInvoiceGetAuthUrlRequest(BaseRequest):
    sp_app_id: str = Field(alias="s_pappid", description="财政局id，需要找财政局提供。")
    order_id: str = Field(description="订单id。")
    money: int = Field(description="订单金额，以分为单位。")
    timestamp: int = Field(description="时间戳。")
    source: str = Field(description="开票来源，web：公众号开票，app：app开票。")
    redirect_url: Optional[str] = Field(None, description="授权成功后跳转页面。")
    ticket: str = Field(description="Api_ticket，参考获取api_ticket接口获取。")


class NoTaxInvoiceInsertRequest(BaseRequest):
    order_id: str = Field(description="财政电子票据order_id。")
    card_id: str = Field(description="财政电子票据card_id。")
    app_id: str = Field(
        alias="appid", description="该订单号授权时使用的appid，一般为执收单位appid。"
    )
    card_ext: JSONObject = Field(description="财政电子票据具体内容。")
