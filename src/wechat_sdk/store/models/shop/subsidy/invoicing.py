from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONNumber
from wechat_sdk.core.models import StatusResponse as StatusResponse


class QueryInvoicingInfoData(BaseResponse):
    name: Optional[str] = Field(None, description="发票抬头, 订单归属人姓名")
    tax_no: Optional[str] = Field(None, description="发票税号, 订单归属人身份证号")
    payment_amount: Optional[JSONNumber] = Field(None, description="用户实付金额")
    subsidy_amount: Optional[JSONNumber] = Field(None, description="国家补贴金额")
    invoice_total_amount: Optional[int] = Field(None, description="开票总金额")
    bar_code: Optional[str] = Field(None, description="69码")
    sn_code: Optional[str] = Field(None, description="sn码")
    imei1: Optional[str] = Field(None, description="imei码")
    imei2: Optional[str] = Field(None, description="imei码")
    transaction_id: Optional[str] = Field(None, description="微信支付单号")
    is_invoice_uploaded: Optional[bool] = Field(None, description="是否已上传发票信息")
    efficiency: Optional[str] = Field(None, description="能效/水效等级")
    goods_model: Optional[str] = Field(None, description="商品型号，从广东银联接口获得")
    goods_name: Optional[str] = Field(None, description="商品名称，从广东银联接口获得")
    brand_name: Optional[str] = Field(None, description="商品品牌，从广东银联接口获得")
    buyer_phone: Optional[str] = Field(None, description="购买人电话")
    give_profit_amount: Optional[JSONNumber] = Field(None, description="商家让利金额")


class QueryInvoicingInfoResponse(BaseResponse):
    data: Optional[QueryInvoicingInfoData] = Field(None, description="回包信息")


class UploadInvoiceFileData(BaseResponse):
    media_id: Optional[str] = Field(None, description="对应一个文件")


class UploadInvoiceFileResponse(BaseResponse):
    data: Optional[UploadInvoiceFileData] = Field(None, description="回包信息")


class QueryInvoicingInfoRequest(BaseRequest):
    order_id: str = Field(description="订单id。")


class UploadInvoiceInfoRequest(BaseRequest):
    order_id: str = Field(description="订单id。")
    invoice_code: Optional[str] = Field(
        None, description="发票代码, 发票类型为90可以选填。"
    )
    invoice_no: str = Field(description="发票号码。")
    invoice_date: str = Field(description="开票时间，秒级时间戳，要求小于当前时间。")
    invoice_media_id: str = Field(
        description="media_id, 需要调用上传国补订单发票上传获得。"
    )
    invoice_type: str = Field(description="发票类型。")
    invoice_check_code: Optional[str] = Field(None, description="发票校验码。")
    invoice_total_amount: int = Field(description="税价合计, 单位(分)。")
    invoice_tax_amount: int = Field(description="发票税额, 单位(分)。")
    sales_enterprise_name: str = Field(description="销售企业名称。")
    tax_payer: str = Field(description="销售方纳税人识别号。")
    num: int = Field(description="数量。")
    service_name: str = Field(description="货物或应税劳务服务名。")
    remark: Optional[str] = Field(
        None, description="请参考国家补贴发票要求说明-备注事项。"
    )
    invoice_goods_model: str = Field(
        description="请参考国家补贴发票要求说明-规格型号。"
    )


class UploadInvoiceFileRequest(BaseRequest):
    file_link: str = Field(description="文件链接，需保证公网可访问。")
