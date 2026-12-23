"""公众号发票报销方的数据模型."""

from typing import List, Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONObject,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class InvoiceListFields(RequestFields, total=False):
    """发票条目.

    Attributes:
        card_id: 卡券 ID。
        encrypt_code: 加密码。
    """

    card_id: Optional[str]
    encrypt_code: Optional[str]


class InvoiceBxGetInvoiceUserInfoInfo(BaseResponse):
    """商品详情结构条目.

    Attributes:
        name: 项目的名称。
        num: 项目的数量。
        unit: 项目的单位，如个。
        price: 项目的单价。
    """

    name: Optional[str] = Field(None, description="项目的名称")
    num: Optional[int] = Field(None, description="项目的数量")
    unit: Optional[str] = Field(None, description="项目的单位，如个")
    price: Optional[int] = Field(None, description="项目的单价")


class InvoiceBxGetInvoiceUserInfo(BaseResponse):
    """用户可在发票票面看到的主要信息.

    Attributes:
        fee: 发票的金额，以分为单位。
        title: 发票的抬头。
        billing_time: 发票的开票时间，为10位时间戳（utc+8）。
        billing_no: 发票的发票号码。
        billing_code: 发票的发票代码。
        info: 商品详情结构。
        fee_without_tax: 不含税金额，以分为单位。
        tax: 税额，以分为单位。
        pdf_url: 这张发票对应的PDF_URL。
        trip_pdf_ur: 其它消费凭证附件对应的URL，如行程单、水单等。
        check_code: 校验码，发票pdf右上角，开票日期下的校验码。
        buyer_number: 购买方纳税人识别号。
        buyer_address_and_phone: 购买方地址、电话。
        buyer_bank_account: 购买方开户行及账号。
        seller_number: 销售方纳税人识别号。
        seller_address_and_phone: 销售方地址、电话。
        seller_bank_account: 销售方开户行及账号。
        remarks: 备注，发票右下角初。
        cashier: 收款人，发票左下角处。
        maker: 开票人，发票下方处。
        reimburse_status: 发票报销状态。
        detail: 明细。
        order_id: 订单标识。
    """

    fee: Optional[int] = Field(None, description="发票的金额，以分为单位")
    title: Optional[str] = Field(None, description="发票的抬头")
    billing_time: Optional[int] = Field(
        None, description="发票的开票时间，为10位时间戳（utc+8）"
    )
    billing_no: Optional[str] = Field(None, description="发票的发票号码")
    billing_code: Optional[str] = Field(None, description="发票的发票代码")
    info: Optional[list[InvoiceBxGetInvoiceUserInfoInfo]] = Field(
        None, description="商品详情结构"
    )
    fee_without_tax: Optional[int] = Field(None, description="不含税金额，以分为单位")
    tax: Optional[JSONNumber] = Field(None, description="税额，以分为单位")
    pdf_url: Optional[str] = Field(None, description="这张发票对应的PDF_URL")
    trip_pdf_ur: Optional[str] = Field(
        None, description="其它消费凭证附件对应的URL，如行程单、水单等"
    )
    check_code: Optional[str] = Field(
        None, description="校验码，发票pdf右上角，开票日期下的校验码"
    )
    buyer_number: Optional[str] = Field(None, description="购买方纳税人识别号")
    buyer_address_and_phone: Optional[str] = Field(None, description="购买方地址、电话")
    buyer_bank_account: Optional[str] = Field(None, description="购买方开户行及账号")
    seller_number: Optional[str] = Field(None, description="销售方纳税人识别号")
    seller_address_and_phone: Optional[str] = Field(
        None, description="销售方地址、电话"
    )
    seller_bank_account: Optional[str] = Field(None, description="销售方开户行及账号")
    remarks: Optional[str] = Field(None, description="备注，发票右下角初")
    cashier: Optional[str] = Field(None, description="收款人，发票左下角处")
    maker: Optional[str] = Field(None, description="开票人，发票下方处")
    reimburse_status: Optional[str] = Field(None, description="发票报销状态")
    detail: Optional[str] = Field(None, description="明细")
    order_id: Optional[str] = Field(None, description="订单标识")


class InvoiceBxGetInvoiceResponse(BaseResponse):
    """查询用户提交报销的单张电子发票详情及 PDF 信息的响应数据.

    Attributes:
        card_id: 发票id。
        begin_time: 发票的有效期起始时间。
        end_time: 发票的有效期截止时间。
        open_id: 用户标识。协议字段为 openid。
        type: 发票的类型，如广东增值税普通发票。
        payee: 发票的收款方。
        detail: 发票详情。
        user_info: 用户可在发票票面看到的主要信息。
    """

    card_id: Optional[str] = Field(None, description="发票id")
    begin_time: Optional[int] = Field(None, description="发票的有效期起始时间")
    end_time: Optional[int] = Field(None, description="发票的有效期截止时间")
    open_id: Optional[str] = Field(None, alias="openid", description="用户标识")
    type: Optional[str] = Field(None, description="发票的类型，如广东增值税普通发票")
    payee: Optional[str] = Field(None, description="发票的收款方")
    detail: Optional[str] = Field(None, description="发票详情")
    user_info: Optional[InvoiceBxGetInvoiceUserInfo] = Field(
        None, description="用户可在发票票面看到的主要信息"
    )


class InvoiceReimburseGetInvoiceBatchItemList(BaseResponse):
    """发票信息条目.

    Attributes:
        card_id: 发票id。
        begin_time: 发票的有效期起始时间。
        end_time: 发票的有效期截止时间。
        open_id: 用户标识。协议字段为 openid。
        type: 发票的类型，如广东增值税普通发票。
        payee: 发票的收款方。
        detail: 发票详情。
        user_info: 用户可在发票票面看到的主要信息。
    """

    card_id: Optional[str] = Field(None, description="发票id")
    begin_time: Optional[int] = Field(None, description="发票的有效期起始时间")
    end_time: Optional[int] = Field(None, description="发票的有效期截止时间")
    open_id: Optional[str] = Field(None, alias="openid", description="用户标识")
    type: Optional[str] = Field(None, description="发票的类型，如广东增值税普通发票")
    payee: Optional[str] = Field(None, description="发票的收款方")
    detail: Optional[str] = Field(None, description="发票详情")
    user_info: Optional[InvoiceBxGetInvoiceUserInfo] = Field(
        None, description="用户可在发票票面看到的主要信息"
    )


class InvoiceReimburseGetInvoiceBatchResponse(BaseResponse):
    """批量查询用户提交报销的电子发票详情及 PDF 信息的响应数据.

    Attributes:
        item_list: 发票信息。
    """

    item_list: Optional[list[InvoiceReimburseGetInvoiceBatchItemList]] = Field(
        None, description="发票信息"
    )


class InvoiceBxGetInvoiceRequest(BaseRequest):
    """查询用户提交报销的单张电子发票详情及 PDF 信息的请求参数.

    Attributes:
        card_id: 卡券 ID。
        encrypt_code: 加密的卡券码。
    """

    card_id: str = Field(description="卡券 ID。")
    encrypt_code: str = Field(description="加密的卡券码。")


class InvoiceBxUpdataInvoiceStatusRequest(BaseRequest):
    """锁定、解锁一张发票或将其标记为已报销的请求参数.

    Attributes:
        card_id: 卡券 ID。
        encrypt_code: 加密的卡券码。
        reimburse_status: 发票报销状态。
    """

    card_id: str = Field(description="卡券 ID。")
    encrypt_code: str = Field(description="加密的卡券码。")
    reimburse_status: str = Field(description="发票报销状态。")


class InvoiceReimburseGetInvoiceBatchRequest(BaseRequest):
    """批量查询用户提交报销的电子发票详情及 PDF 信息的请求参数.

    Attributes:
        item_list: 待查询的发票列表，每项包含 card_id（发票卡券 ID）和 encrypt_code（发票卡券的加密代码），均为字符串。
    """

    item_list: List[JSONObject] = Field(
        description="待查询的发票列表，每项包含 card_id（发票卡券 ID）和 encrypt_code（发票卡券的加密代码），均为字符串。"
    )


class InvoiceReimburseUpdateStatusBatchRequest(BaseRequest):
    """批量更新电子发票的报销状态的请求参数.

    Attributes:
        open_id: 用户openid。
        reimburse_status: 发票报销状态。
        invoice_list: 发票列表。
    """

    open_id: str = Field(alias="openid", description="用户openid。")
    reimburse_status: str = Field(description="发票报销状态。")
    invoice_list: List[RequestObject[InvoiceListFields]] = Field(
        description="发票列表。"
    )
