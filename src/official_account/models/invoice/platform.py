from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONObject
from wechat_sdk.core.models import StatusResponse as StatusResponse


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
    card_ext: JSONObject = Field(description="发票具体内容。")


class InvoicePlatformCreateCardRequest(BaseRequest):
    invoice_info: JSONObject = Field(description="发票模板对象。")
