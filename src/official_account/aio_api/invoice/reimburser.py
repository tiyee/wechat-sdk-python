# Generated from src/official_account/api/invoice/reimburser.py by tools/generate_aio_api.py.
"""微信公众号 invoice/reimburser 接口。"""

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.official_account.aio_api._base import OfficialAccountAPI
from wechat_sdk.official_account.models.invoice.reimburser import (
    InvoiceBxGetInvoiceRequest,
    InvoiceBxGetInvoiceResponse,
    InvoiceBxUpdataInvoiceStatusRequest,
    InvoiceReimburseGetInvoiceBatchRequest,
    InvoiceReimburseGetInvoiceBatchResponse,
    InvoiceReimburseUpdateStatusBatchRequest,
    StatusResponse,
)

from ....core.request import JSON


class ReimburserAPI(OfficialAccountAPI):
    @validate_request
    async def invoice_bx_get_invoice(
        self, card_id: str, encrypt_code: str
    ) -> InvoiceBxGetInvoiceResponse:
        """接口英文名：invoicebxgetinvoice

        该接口用于查询用户提交报销的单张电子发票详情及 PDF 信息。

        :param card_id: 卡券 ID。
        :type card_id: str
        :param encrypt_code: 加密的卡券码。
        :type encrypt_code: str
        :returns: InvoiceBxGetInvoiceResponse 对象，包含 card_id、begin_time、end_time、open_id 等字段。
        :rtype: InvoiceBxGetInvoiceResponse

        适用账号：服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/invoice/reimburser/api_invoicebxgetinvoice.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/reimburser/api_invoicebxgetinvoice.md
        自助打印页面：https://developers.weixin.qq.com/doc/service/api/invoice/reimbursement/api_invoicebxgetinvoice.html
        自助打印 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/reimbursement/api_invoicebxgetinvoice.md
        """
        return await self._arequest(
            "POST",
            "/card/invoice/reimburse/getinvoiceinfo",
            json=InvoiceBxGetInvoiceRequest(
                card_id=card_id, encrypt_code=encrypt_code
            ).to_payload(),
            result_processor=response_parser(InvoiceBxGetInvoiceResponse),
        )

    @validate_request
    async def invoice_bx_updata_invoice_status(
        self, card_id: str, encrypt_code: str, reimburse_status: str
    ) -> StatusResponse:
        """接口英文名：invoicebxupdatainvoicestatus

        该接口用于锁定、解锁一张发票或将其标记为已报销。

        :param card_id: 卡券 ID。
        :type card_id: str
        :param encrypt_code: 加密的卡券码。
        :type encrypt_code: str
        :param reimburse_status: 发票报销状态。
        :type reimburse_status: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/invoice/reimburser/api_invoicebxupdatainvoicestatus.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/reimburser/api_invoicebxupdatainvoicestatus.md
        自助打印页面：https://developers.weixin.qq.com/doc/service/api/invoice/reimbursement/api_invoicebxupdatainvoicestatus.html
        自助打印 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/reimbursement/api_invoicebxupdatainvoicestatus.md
        """
        return await self._arequest(
            "POST",
            "/card/invoice/reimburse/updateinvoicestatus",
            json=InvoiceBxUpdataInvoiceStatusRequest(
                card_id=card_id,
                encrypt_code=encrypt_code,
                reimburse_status=reimburse_status,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def invoice_reimburse_get_invoice_batch(
        self, item_list: list[JSON]
    ) -> InvoiceReimburseGetInvoiceBatchResponse:
        """接口英文名：invoicereimbursegetinvoicebatch

        该接口用于批量查询用户提交报销的电子发票详情及 PDF 信息。

        :param item_list: 待查询的发票列表，每项包含 card_id（发票卡券 ID）和 encrypt_code（发票卡券的加密代码），均为字符串。
        :type item_list: list[JSON]
        :returns: InvoiceReimburseGetInvoiceBatchResponse 对象中的 item_list 表示发票信息。
        :rtype: InvoiceReimburseGetInvoiceBatchResponse

        适用账号：服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/invoice/reimburser/api_invoicereimbursegetinvoicebatch.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/reimburser/api_invoicereimbursegetinvoicebatch.md
        自助打印页面：https://developers.weixin.qq.com/doc/service/api/invoice/reimbursement/api_invoicereimbursegetinvoicebatch.html
        自助打印 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/reimbursement/api_invoicereimbursegetinvoicebatch.md
        """
        return await self._arequest(
            "POST",
            "/card/invoice/reimburse/getinvoicebatch",
            json=InvoiceReimburseGetInvoiceBatchRequest(
                item_list=item_list
            ).to_payload(),
            result_processor=response_parser(InvoiceReimburseGetInvoiceBatchResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def invoice_reimburse_update_status_batch(
        self, open_id: str, reimburse_status: str, invoice_list: list[JSON]
    ) -> StatusResponse:
        """接口英文名：invoicereimburseupdatestatusbatch

        该接口用于批量更新电子发票的报销状态。

        :param open_id: 用户openid。
        :type open_id: str
        :param reimburse_status: 发票报销状态。
        :type reimburse_status: str
        :param invoice_list: 发票列表。
            每个元素使用以下字段。

            - card_id（str，发票卡券的card_id）
            - encrypt_code（str，发票卡券的加密code，和card_id共同构成一张发票卡券的唯一标识）

        :type invoice_list: list[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/invoice/reimburser/api_invoicereimburseupdatestatusbatch.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/reimburser/api_invoicereimburseupdatestatusbatch.md
        自助打印页面：https://developers.weixin.qq.com/doc/service/api/invoice/reimbursement/api_invoicereimburseupdatestatusbatch.html
        自助打印 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/reimbursement/api_invoicereimburseupdatestatusbatch.md
        """
        return await self._arequest(
            "POST",
            "/card/invoice/reimburse/updatestatusbatch",
            json=InvoiceReimburseUpdateStatusBatchRequest(
                openid=open_id,
                reimburse_status=reimburse_status,
                invoice_list=invoice_list,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
