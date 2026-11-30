from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class InvoicebizgetselecttitleurlResponse(BaseResponse):
    url: Optional[str] = Field(None, description="专属抬头链接")


class InvoiceBizGetUserTitleUrlResponse(BaseResponse):
    url: Optional[str] = Field(None, description="用户确认链接")


class InvoiceScanTitleResponse(BaseResponse):
    title_type: Optional[int] = Field(None, description="0-单位抬头，1-个人抬头")
    title: Optional[str] = Field(None, description="发票抬头")
    phone: Optional[str] = Field(None, description="联系方式")
    tax_no: Optional[str] = Field(None, description="税号")
    addr: Optional[str] = Field(None, description="地址")
    bank_type: Optional[str] = Field(None, description="银行类型")
    bank_no: Optional[str] = Field(None, description="银行号码")


class InvoicebizgetselecttitleurlRequest(BaseRequest):
    attach: Optional[str] = Field(
        None, description="附加字段，用户提交发票时会发给商户。"
    )
    biz_name: Optional[str] = Field(None, description="将商户名称显示给用户看。")


class InvoiceBizGetUserTitleUrlRequest(BaseRequest):
    title: Optional[str] = Field(None, description="发票抬头，user_fill为0时必填。")
    phone: Optional[str] = Field(None, description="联系方式，必须是数字或“-”。")
    tax_no: Optional[str] = Field(
        None,
        min_length=15,
        max_length=20,
        description="税号，必须是15-20位数字或者英文字母。",
    )
    addr: Optional[str] = Field(None, description="地址。")
    bank_type: Optional[str] = Field(None, description="银行类型。")
    bank_no: Optional[str] = Field(None, description="银行号码。")
    user_fill: Optional[int] = Field(
        None, description="0:企业设置的抬头，1:用户自己填写抬头。"
    )
    out_title_id: Optional[str] = Field(None, description="开票码。")


class InvoiceScanTitleRequest(BaseRequest):
    scan_text: str = Field(description="扫码获取的原始数据。")
