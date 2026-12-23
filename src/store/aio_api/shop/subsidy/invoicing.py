# Generated from src/store/api/shop/subsidy/invoicing.py by tools/generate_aio_api.py.
"""微信小店补贴开票接口."""

from typing import Optional

from .....core.request import validate_request
from .....core.responses import response_parser
from ....models.shop.subsidy.invoicing import (
    QueryInvoicingInfoRequest,
    QueryInvoicingInfoResponse,
    StatusResponse,
    UploadInvoiceFileRequest,
    UploadInvoiceFileResponse,
    UploadInvoiceInfoRequest,
)
from ..._api import StoreAPI


class InvoicingAPI(StoreAPI):
    """微信小店补贴开票接口."""

    @validate_request
    async def query_invoicing_info(
        self, *, order_id: str
    ) -> QueryInvoicingInfoResponse:
        """接口英文名：query_invoicing_info.

        该接口用于获取国补订单开票信息。

        Args:
            order_id (str): 订单id。

        Returns:
            QueryInvoicingInfoResponse: 业务结果位于 data，其中的字段有 name、tax_no、payment_amount。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/subsidy/invoicing/api_query_invoicing_info.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/subsidy/query_invoicing_info",
            json=QueryInvoicingInfoRequest(order_id=order_id).to_payload(),
            result_processor=response_parser(QueryInvoicingInfoResponse),
        )

    @validate_request
    async def upload_invoice_info(
        self,
        *,
        order_id: str,
        invoice_no: str,
        invoice_date: str,
        invoice_media_id: str,
        invoice_type: str,
        invoice_total_amount: int,
        invoice_tax_amount: int,
        sales_enterprise_name: str,
        tax_payer: str,
        num: int,
        service_name: str,
        invoice_goods_model: str,
        invoice_code: Optional[str] = None,
        invoice_check_code: Optional[str] = None,
        remark: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：upload_invoice_info.

        该接口用于上传国补订单发票信息。

        Args:
            order_id (str): 订单id。
            invoice_no (str): 发票号码。
            invoice_date (str): 开票时间，秒级时间戳，要求小于当前时间。
            invoice_media_id (str): media_id, 需要调用上传国补订单发票上传获得。
            invoice_type (str): 发票类型。
            invoice_total_amount (int): 税价合计, 单位(分)。
            invoice_tax_amount (int): 发票税额, 单位(分)。
            sales_enterprise_name (str): 销售企业名称。
            tax_payer (str): 销售方纳税人识别号。
            num (int): 数量。
            service_name (str): 货物或应税劳务服务名。
            invoice_goods_model (str): 请参考国家补贴发票要求说明-规格型号。
            invoice_code (Optional[str]): 发票代码, 发票类型为90可以选填。
            invoice_check_code (Optional[str]): 发票校验码。
            remark (Optional[str]): 请参考国家补贴发票要求说明-备注事项。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/subsidy/invoicing/api_upload_invoice_info.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/subsidy/upload_invoice_info",
            json=UploadInvoiceInfoRequest(
                order_id=order_id,
                invoice_code=invoice_code,
                invoice_no=invoice_no,
                invoice_date=invoice_date,
                invoice_media_id=invoice_media_id,
                invoice_type=invoice_type,
                invoice_check_code=invoice_check_code,
                invoice_total_amount=invoice_total_amount,
                invoice_tax_amount=invoice_tax_amount,
                sales_enterprise_name=sales_enterprise_name,
                tax_payer=tax_payer,
                num=num,
                service_name=service_name,
                remark=remark,
                invoice_goods_model=invoice_goods_model,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def upload_invoice_file(self, *, file_link: str) -> UploadInvoiceFileResponse:
        """接口英文名：upload_invoice_file.

        该接口用于上传国补订单发票文件。

        Args:
            file_link (str): 文件链接，需保证公网可访问。

        Returns:
            UploadInvoiceFileResponse: 业务结果位于 data，其中的字段有 media_id。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/subsidy/invoicing/api_upload_invoice_file.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/subsidy/upload_invoice_file",
            json=UploadInvoiceFileRequest(file_link=file_link).to_payload(),
            result_processor=response_parser(UploadInvoiceFileResponse),
        )
