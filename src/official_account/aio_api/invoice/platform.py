# Generated from src/official_account/api/invoice/platform.py by tools/generate_aio_api.py.
"""微信公众号 invoice/platform 接口。"""

from wechat_sdk.core.models import EmptyRequest
from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.official_account.aio_api._base import OfficialAccountAPI
from wechat_sdk.official_account.models.invoice.platform import (
    InsertInvoiceRequest,
    InsertInvoiceResponse,
    InvoiceKpUpdataInvoiceStatusRequest,
    InvoicePlatformCreateCardRequest,
    InvoicePlatformCreateCardResponse,
    InvoicePlatformGetPdfRequest,
    InvoicePlatformGetPdfResponse,
    InvoicePlatformSetPdfResponse,
    SetInvoiceUrlResponse,
    StatusResponse,
)

from ....core.request import JSON, File, open_media


class InvoicePlatformAPI(OfficialAccountAPI):
    @validate_request
    async def invoice_kp_updata_invoice_status(
        self, card_id: str, code: str, reimburse_status: str
    ) -> StatusResponse:
        """接口英文名：invoicekpupdatainvoicestatus

        该接口用于更新用户卡包中发票卡券的状态。

        :param card_id: 发票 id。
        :type card_id: str
        :param code: 发票 code。
        :type code: str
        :param reimburse_status: 发票报销状态。
        :type reimburse_status: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/invoice/platform/api_invoicekpupdatainvoicestatus.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/platform/api_invoicekpupdatainvoicestatus.md
        财政电子票据页面：https://developers.weixin.qq.com/doc/service/api/invoice/FiscalReceipt/api_invoicekpupdatainvoicestatus.html
        财政电子票据 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/FiscalReceipt/api_invoicekpupdatainvoicestatus.md
        """
        return await self._arequest(
            "POST",
            "/card/invoice/platform/updatestatus",
            json=InvoiceKpUpdataInvoiceStatusRequest(
                card_id=card_id, code=code, reimburse_status=reimburse_status
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def invoice_platform_get_pdf(
        self, action: str, s_media_id: str
    ) -> InvoicePlatformGetPdfResponse:
        """接口英文名：invoiceplatformgetpdf

        该接口用于通过文件标识查询已上传的发票或消费凭证 PDF。

        :param action: 填“get_url”。
        :type action: str
        :param s_media_id: 发票s_media_id。
        :type s_media_id: str
        :returns: InvoicePlatformGetPdfResponse 对象，包含 pdf_url、pdf_url_expire_time。
        :rtype: InvoicePlatformGetPdfResponse

        适用账号：服务号（需申请）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/invoice/platform/api_invoiceplatformgetpdf.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/platform/api_invoiceplatformgetpdf.md
        财政电子票据页面：https://developers.weixin.qq.com/doc/service/api/invoice/FiscalReceipt/api_invoiceplatformgetpdf.html
        财政电子票据 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/FiscalReceipt/api_invoiceplatformgetpdf.md
        """
        return await self._arequest(
            "POST",
            "/card/invoice/platform/getpdf",
            json=InvoicePlatformGetPdfRequest(
                action=action, s_media_id=s_media_id
            ).to_payload(),
            result_processor=response_parser(InvoicePlatformGetPdfResponse),
        )

    @validate_request
    async def invoice_platform_set_pdf(
        self, pdf: File
    ) -> InvoicePlatformSetPdfResponse:
        """接口英文名：invoiceplatformsetpdf

        该接口用于上传发票或消费凭证 PDF，获取关联卡券所需的文件标识。

        :param pdf: form-data中媒体文件标识，有filename、filelength、content-type等信息。
        :type pdf: File
        :returns: InvoicePlatformSetPdfResponse 对象中的 s_media_id 表示64位整数。
        :rtype: InvoicePlatformSetPdfResponse

        适用账号：服务号（需申请）。
        以 multipart 字段 pdf 上传文件。成功响应包含 s_media_id。
        官方页面：https://developers.weixin.qq.com/doc/service/api/invoice/platform/api_invoiceplatformsetpdf.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/platform/api_invoiceplatformsetpdf.md
        财政电子票据页面：https://developers.weixin.qq.com/doc/service/api/invoice/FiscalReceipt/api_invoiceplatformsetpdf.html
        财政电子票据 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/FiscalReceipt/api_invoiceplatformsetpdf.md
        """
        with open_media(pdf) as stream:
            return await self._arequest(
                "POST",
                "/card/invoice/platform/setpdf",
                files={"pdf": ("invoice.pdf", stream, "application/pdf")},
                result_processor=response_parser(InvoicePlatformSetPdfResponse),
            )

    @validate_request
    async def set_invoice_url(self) -> SetInvoiceUrlResponse:
        """接口英文名：setinvoiceurl

        该接口用于获取包含开票平台识别码的专属预开票链接。

        :returns: SetInvoiceUrlResponse 对象中的 invoice_url 表示该开票平台专用的授权链接。
        :rtype: SetInvoiceUrlResponse

        适用账号：服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/invoice/platform/api_setinvoiceurl.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/platform/api_setinvoiceurl.md
        财政电子票据页面：https://developers.weixin.qq.com/doc/service/api/invoice/FiscalReceipt/api_setinvoiceurl.html
        财政电子票据 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/FiscalReceipt/api_setinvoiceurl.md
        """
        return await self._arequest(
            "POST",
            "/card/invoice/seturl",
            json=EmptyRequest().to_payload(),
            result_processor=response_parser(SetInvoiceUrlResponse),
        )


class PlatformAPI(InvoicePlatformAPI):
    @renamed_keywords(appid="app_id")
    @validate_request
    async def insert_invoice(
        self, order_id: str, card_id: str, app_id: str, card_ext: JSON
    ) -> InsertInvoiceResponse:
        """接口英文名：insertinvoice

        该接口用于将用户已授权的电子发票以卡券形式放入微信卡包。

        :param order_id: 发票order_id，既商户给用户授权开票的订单号。
        :type order_id: str
        :param card_id: 发票card_id。
        :type card_id: str
        :param app_id: 该订单号授权时使用的appid，一般为商户appid。
        :type app_id: str
        :param card_ext: 发票具体内容。

            - nonce_str（str，随机字符串，防止重复）
            - user_card（对象，用户信息结构体）

        :type card_ext: JSON
        :returns: InsertInvoiceResponse 对象，包含 code、open_id、union_id。
        :rtype: InsertInvoiceResponse

        适用账号：服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/invoice/platform/api_insertinvoice.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/platform/api_insertinvoice.md
        """
        return await self._arequest(
            "POST",
            "/card/invoice/insert",
            json=InsertInvoiceRequest(
                order_id=order_id, card_id=card_id, appid=app_id, card_ext=card_ext
            ).to_payload(),
            result_processor=response_parser(InsertInvoiceResponse),
        )

    @validate_request
    async def invoice_platform_create_card(
        self, invoice_info: JSON
    ) -> InvoicePlatformCreateCardResponse:
        """接口英文名：invoiceplatformcreatecard

        该接口用于为商户创建发票卡券模板，供后续开票使用。

        :param invoice_info: 发票模板对象。

            - base_info（对象，发票卡券模板基础信息）
            - payee（str，收款方（开票方）全称，显示在发票详情内）
            - type（str，发票类型）

        :type invoice_info: JSON
        :returns: 包含 card_id 的 InvoicePlatformCreateCardResponse 对象。
        :rtype: InvoicePlatformCreateCardResponse

        适用账号：服务号（需申请）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/invoice/platform/api_invoiceplatformcreatecard.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/platform/api_invoiceplatformcreatecard.md
        """
        return await self._arequest(
            "POST",
            "/card/invoice/platform/createcard",
            json=InvoicePlatformCreateCardRequest(
                invoice_info=invoice_info
            ).to_payload(),
            result_processor=response_parser(InvoicePlatformCreateCardResponse),
        )
