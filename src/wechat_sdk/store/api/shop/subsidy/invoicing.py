from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.subsidy.invoicing import (
    QueryInvoicingInfoRequest,
    QueryInvoicingInfoResponse,
    StatusResponse,
    UploadInvoiceFileRequest,
    UploadInvoiceFileResponse,
    UploadInvoiceInfoRequest,
)


class InvoicingAPI(StoreAPI):
    @validate_request
    def query_invoicing_info(
        self, *, order_id: str
    ) -> AccountResponse[QueryInvoicingInfoResponse]:
        """接口英文名：query_invoicing_info

        该接口用于获取国补订单开票信息。

        :param order_id: 订单id。
        :type order_id: str
        :returns: QueryInvoicingInfoResponse 对象，业务结果位于 data，其中的字段有 name、tax_no、payment_amount。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[QueryInvoicingInfoResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/subsidy/invoicing/api_query_invoicing_info.md
        """
        return self._request(
            "POST",
            "/channels/ec/subsidy/query_invoicing_info",
            json=QueryInvoicingInfoRequest(order_id=order_id).to_payload(),
            result_processor=account_response_parser(QueryInvoicingInfoResponse),
        )

    @validate_request
    def upload_invoice_info(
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
        """接口英文名：upload_invoice_info

        该接口用于上传国补订单发票信息。

        :param order_id: 订单id。
        :type order_id: str
        :param invoice_no: 发票号码。
        :type invoice_no: str
        :param invoice_date: 开票时间，秒级时间戳，要求小于当前时间。
        :type invoice_date: str
        :param invoice_media_id: media_id, 需要调用上传国补订单发票上传获得。
        :type invoice_media_id: str
        :param invoice_type: 发票类型。
        :type invoice_type: str
        :param invoice_total_amount: 税价合计, 单位(分)。
        :type invoice_total_amount: int
        :param invoice_tax_amount: 发票税额, 单位(分)。
        :type invoice_tax_amount: int
        :param sales_enterprise_name: 销售企业名称。
        :type sales_enterprise_name: str
        :param tax_payer: 销售方纳税人识别号。
        :type tax_payer: str
        :param num: 数量。
        :type num: int
        :param service_name: 货物或应税劳务服务名。
        :type service_name: str
        :param invoice_goods_model: 请参考国家补贴发票要求说明-规格型号。
        :type invoice_goods_model: str
        :param invoice_code: 发票代码, 发票类型为90可以选填。
        :type invoice_code: Optional[str]
        :param invoice_check_code: 发票校验码。
        :type invoice_check_code: Optional[str]
        :param remark: 请参考国家补贴发票要求说明-备注事项。
        :type remark: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/subsidy/invoicing/api_upload_invoice_info.md
        """
        return self._request(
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
    def upload_invoice_file(
        self, *, file_link: str
    ) -> AccountResponse[UploadInvoiceFileResponse]:
        """接口英文名：upload_invoice_file

        该接口用于上传国补订单发票文件。

        :param file_link: 文件链接，需保证公网可访问。
        :type file_link: str
        :returns: UploadInvoiceFileResponse 对象，业务结果位于 data，其中的字段有 media_id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[UploadInvoiceFileResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/subsidy/invoicing/api_upload_invoice_file.md
        """
        return self._request(
            "POST",
            "/channels/ec/subsidy/upload_invoice_file",
            json=UploadInvoiceFileRequest(file_link=file_link).to_payload(),
            result_processor=account_response_parser(UploadInvoiceFileResponse),
        )
