# Generated from src/official_account/api/invoice/fiscal_receipt.py by tools/generate_aio_api.py.
"""微信公众号 invoice/fiscal_receipt 接口。"""

from typing import Optional

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.official_account.models.invoice.fiscal_receipt import (
    NoTaxInvoiceCreateCardInvoiceInfoRequest,
    NoTaxInvoiceCreateCardRequest,
    NoTaxInvoiceCreateCardResponse,
    NoTaxInvoiceGetAuthUrlRequest,
    NoTaxInvoiceGetAuthUrlResponse,
    NoTaxInvoiceInsertRequest,
    NoTaxInvoiceInsertResponse,
)

from ....core.request import JSON
from .auth import InvoiceAuthAPI
from .platform import InvoicePlatformAPI


class FiscalReceiptAPI(InvoiceAuthAPI, InvoicePlatformAPI):
    @validate_request
    async def no_tax_invoice_create_card(
        self, base_info: JSON, payee: str
    ) -> NoTaxInvoiceCreateCardResponse:
        """接口英文名：notaxinvoicecreatecard

        该接口用于为执收单位创建财政电子票据模板。

        :param base_info: 财政电子票据信息。

            - logo_url（str，财政局LOGO，请参考上传图片接口）

        :type base_info: JSON
        :param payee: 收款方（开票方）全称，显示在财政电子票据详情内。
        :type payee: str
        :returns: NoTaxInvoiceCreateCardResponse 对象中的 card_id 表示票据card_id。
        :rtype: NoTaxInvoiceCreateCardResponse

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
        """接口英文名：notaxinvoicegetauthurl

        该接口用于获取供用户授权领取财政电子票据的页面链接。

        :param sp_app_id: 财政局id，需要找财政局提供。
        :type sp_app_id: str
        :param order_id: 订单id。
        :type order_id: str
        :param money: 订单金额，以分为单位。
        :type money: int
        :param timestamp: 时间戳。
        :type timestamp: int
        :param source: 开票来源，web：公众号开票，app：app开票。
        :type source: str
        :param ticket: Api_ticket，参考获取api_ticket接口获取。
        :type ticket: str
        :param redirect_url: 授权成功后跳转页面。
        :type redirect_url: Optional[str]
        :returns: NoTaxInvoiceGetAuthUrlResponse 对象，包含 auth_url、expire_time。
        :rtype: NoTaxInvoiceGetAuthUrlResponse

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
        """接口英文名：notaxinvoiceinsert

        该接口用于将指定订单的财政电子票据放入已授权用户的微信卡包。

        :param order_id: 财政电子票据order_id。
        :type order_id: str
        :param card_id: 财政电子票据card_id。
        :type card_id: str
        :param app_id: 该订单号授权时使用的appid，一般为执收单位appid。
        :type app_id: str
        :param card_ext: 财政电子票据具体内容。

            - user_card（对象，用户信息结构体）

        :type card_ext: JSON
        :returns: NoTaxInvoiceInsertResponse 对象，包含 code、open_id。
        :rtype: NoTaxInvoiceInsertResponse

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
