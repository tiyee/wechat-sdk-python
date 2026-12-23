# Generated from src/official_account/api/invoice/fiscal_receipt.py by tools/generate_aio_api.py.
"""公众号财政票据接口."""

from typing import Optional

from ....core.request import JSON, renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.invoice.fiscal_receipt import (
    NoTaxInvoiceCreateCardInvoiceInfoRequest,
    NoTaxInvoiceCreateCardRequest,
    NoTaxInvoiceCreateCardResponse,
    NoTaxInvoiceGetAuthUrlRequest,
    NoTaxInvoiceGetAuthUrlResponse,
    NoTaxInvoiceInsertRequest,
    NoTaxInvoiceInsertResponse,
)
from .auth import InvoiceAuthAPI
from .platform import InvoicePlatformAPI


class FiscalReceiptAPI(InvoiceAuthAPI, InvoicePlatformAPI):
    """公众号财政票据接口."""

    @validate_request
    async def no_tax_invoice_create_card(
        self, base_info: JSON, payee: str
    ) -> NoTaxInvoiceCreateCardResponse:
        """接口英文名：notaxinvoicecreatecard.

        该接口用于为执收单位创建财政电子票据模板。

        Args:
            base_info (JSON): 财政电子票据信息。

                - logo_url（str，财政局LOGO，请参考上传图片接口）
            payee (str): 收款方（开票方）全称，显示在财政电子票据详情内。

        Returns:
            NoTaxInvoiceCreateCardResponse: card_id 表示票据card_id。

        Notes:
            适用账号：服务号（需申请）。
            按请求示例将 base_info、payee 包在 invoice_info 内。
            官方页面：https://developers.weixin.qq.com/doc/service/api/invoice/FiscalReceipt/api_notaxinvoicecreatecard.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/FiscalReceipt/api_notaxinvoicecreatecard.md
        """
        return await self._arequest(
            "POST",
            "/nontax/createbillcard",
            json=NoTaxInvoiceCreateCardRequest(
                invoice_info=NoTaxInvoiceCreateCardInvoiceInfoRequest(
                    base_info=base_info, payee=payee
                )
            ).to_payload(),
            result_processor=response_parser(NoTaxInvoiceCreateCardResponse),
        )

    @renamed_keywords(s_pappid="sp_app_id")
    @validate_request
    async def no_tax_invoice_get_auth_url(
        self,
        sp_app_id: str,
        order_id: str,
        money: int,
        timestamp: int,
        source: str,
        ticket: str,
        *,
        redirect_url: Optional[str] = None,
    ) -> NoTaxInvoiceGetAuthUrlResponse:
        """接口英文名：notaxinvoicegetauthurl.

        该接口用于获取供用户授权领取财政电子票据的页面链接。

        Args:
            sp_app_id (str): 财政局id，需要找财政局提供。
            order_id (str): 订单id。
            money (int): 订单金额，以分为单位。
            timestamp (int): 时间戳。
            source (str): 开票来源，web：公众号开票，app：app开票。
            ticket (str): Api_ticket，参考获取api_ticket接口获取。
            redirect_url (Optional[str]): 授权成功后跳转页面。

        Returns:
            NoTaxInvoiceGetAuthUrlResponse: 包含 auth_url、expire_time。

        Notes:
            适用账号：服务号（需申请）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/invoice/FiscalReceipt/api_notaxinvoicegetauthurl.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/FiscalReceipt/api_notaxinvoicegetauthurl.md
        """
        return await self._arequest(
            "POST",
            "/nontax/getbillauthurl",
            json=NoTaxInvoiceGetAuthUrlRequest(
                s_pappid=sp_app_id,
                order_id=order_id,
                money=money,
                timestamp=timestamp,
                source=source,
                redirect_url=redirect_url,
                ticket=ticket,
            ).to_payload(),
            result_processor=response_parser(NoTaxInvoiceGetAuthUrlResponse),
        )

    @renamed_keywords(appid="app_id")
    @validate_request
    async def no_tax_invoice_insert(
        self, order_id: str, card_id: str, app_id: str, card_ext: JSON
    ) -> NoTaxInvoiceInsertResponse:
        """接口英文名：notaxinvoiceinsert.

        该接口用于将指定订单的财政电子票据放入已授权用户的微信卡包。

        Args:
            order_id (str): 财政电子票据order_id。
            card_id (str): 财政电子票据card_id。
            app_id (str): 该订单号授权时使用的appid，一般为执收单位appid。
            card_ext (JSON): 财政电子票据具体内容。

                - user_card（对象，用户信息结构体）

        Returns:
            NoTaxInvoiceInsertResponse: 包含 code、open_id。

        Notes:
            适用账号：服务号（需申请）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/invoice/FiscalReceipt/api_notaxinvoiceinsert.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/FiscalReceipt/api_notaxinvoiceinsert.md
        """
        return await self._arequest(
            "POST",
            "/nontax/insertbill",
            json=NoTaxInvoiceInsertRequest(
                order_id=order_id, card_id=card_id, appid=app_id, card_ext=card_ext
            ).to_payload(),
            result_processor=response_parser(NoTaxInvoiceInsertResponse),
        )
