# Generated from src/official_account/api/invoice/name.py by tools/generate_aio_api.py.
"""公众号发票抬头接口."""

from typing import Optional

from ....core.request import validate_request
from ....core.responses import response_parser
from ...models.invoice.name import (
    InvoiceBizGetSelectTitleUrlRequest,
    InvoiceBizGetSelectTitleUrlResponse,
    InvoiceBizGetUserTitleUrlRequest,
    InvoiceBizGetUserTitleUrlResponse,
    InvoiceScanTitleRequest,
    InvoiceScanTitleResponse,
)
from .._base import OfficialAccountAPI


class NameAPI(OfficialAccountAPI):
    """公众号发票抬头接口."""

    @validate_request
    async def invoice_biz_get_select_title_url(
        self,
        *,
        attach: Optional[str] = None,
        biz_name: Optional[str] = None,
    ) -> InvoiceBizGetSelectTitleUrlResponse:
        """接口英文名：invoicebizgetselecttitleurl.

        该接口用于获取商户专属链接，供用户扫码选择发票抬头。

        Args:
            attach (Optional[str]): 附加字段，用户提交发票时会发给商户。
            biz_name (Optional[str]): 将商户名称显示给用户看。

        Returns:
            InvoiceBizGetSelectTitleUrlResponse: url 表示专属抬头链接。

        Notes:
            适用账号：服务号（可调用）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/invoice/name/api_invoicebizgetselecttitleurl.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/name/api_invoicebizgetselecttitleurl.md
        """
        return await self._arequest(
            "POST",
            "/card/invoice/biz/getselecttitleurl",
            json=InvoiceBizGetSelectTitleUrlRequest(
                attach=attach, biz_name=biz_name
            ).to_payload(),
            result_processor=response_parser(InvoiceBizGetSelectTitleUrlResponse),
        )

    @validate_request
    async def invoice_biz_get_user_title_url(
        self,
        *,
        title: Optional[str] = None,
        phone: Optional[str] = None,
        tax_no: Optional[str] = None,
        addr: Optional[str] = None,
        bank_type: Optional[str] = None,
        bank_no: Optional[str] = None,
        user_fill: Optional[int] = None,
        out_title_id: Optional[str] = None,
    ) -> InvoiceBizGetUserTitleUrlResponse:
        """接口英文名：invoicebizgetusertitleurl.

        该接口用于生成供用户确认并保存发票抬头的链接。

        Args:
            title (Optional[str]): 发票抬头，user_fill为0时必填。
            phone (Optional[str]): 联系方式，必须是数字或“-”。
            tax_no (Optional[str]): 税号，必须是15-20位数字或者英文字母。
            addr (Optional[str]): 地址。
            bank_type (Optional[str]): 银行类型。
            bank_no (Optional[str]): 银行号码。
            user_fill (Optional[int]): 0:企业设置的抬头，1:用户自己填写抬头。
            out_title_id (Optional[str]): 开票码。

        Returns:
            InvoiceBizGetUserTitleUrlResponse: url 表示用户确认链接。

        Notes:
            适用账号：服务号（可调用）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/invoice/name/api_invoicebizgetusertitleurl.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/name/api_invoicebizgetusertitleurl.md
        """
        return await self._arequest(
            "POST",
            "/card/invoice/biz/getusertitleurl",
            json=InvoiceBizGetUserTitleUrlRequest(
                title=title,
                phone=phone,
                tax_no=tax_no,
                addr=addr,
                bank_type=bank_type,
                bank_no=bank_no,
                user_fill=user_fill,
                out_title_id=out_title_id,
            ).to_payload(),
            result_processor=response_parser(InvoiceBizGetUserTitleUrlResponse),
        )

    @validate_request
    async def invoice_scan_title(self, scan_text: str) -> InvoiceScanTitleResponse:
        """接口英文名：invoicescantitle.

        该接口用于解析用户出示的发票抬头二维码，获取对应的抬头信息。

        Args:
            scan_text (str): 扫码获取的原始数据。

        Returns:
            InvoiceScanTitleResponse: 包含 title_type、title、phone、tax_no 等字段。

        Notes:
            适用账号：服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/invoice/name/api_invoicescantitle.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/name/api_invoicescantitle.md
        """
        return await self._arequest(
            "POST",
            "/card/invoice/scantitle",
            json=InvoiceScanTitleRequest(scan_text=scan_text).to_payload(),
            result_processor=response_parser(InvoiceScanTitleResponse),
        )
