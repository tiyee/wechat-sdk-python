"""微信公众号 invoice/name 接口。"""

from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.official_account.models.invoice.name import (
    InvoicebizgetselecttitleurlRequest,
    InvoicebizgetselecttitleurlResponse,
    InvoiceBizGetUserTitleUrlRequest,
    InvoiceBizGetUserTitleUrlResponse,
    InvoiceScanTitleRequest,
    InvoiceScanTitleResponse,
)

from ...base_api import OfficialAccountAPI


class NameAPI(OfficialAccountAPI):
    @validate_request
    def invoicebizgetselecttitleurl(
        self,
        *,
        attach: Optional[str] = None,
        biz_name: Optional[str] = None,
    ) -> AccountResponse[InvoicebizgetselecttitleurlResponse]:
        """接口英文名：invoicebizgetselecttitleurl

        该接口用于获取商户专属链接，供用户扫码选择发票抬头。

        :param attach: 附加字段，用户提交发票时会发给商户。
        :type attach: Optional[str]
        :param biz_name: 将商户名称显示给用户看。
        :type biz_name: Optional[str]
        :returns: InvoicebizgetselecttitleurlResponse 对象中的 url 表示专属抬头链接。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[InvoicebizgetselecttitleurlResponse]

        适用账号：服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/invoice/name/api_invoicebizgetselecttitleurl.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/name/api_invoicebizgetselecttitleurl.md
        """
        return self._request(
            "POST",
            "/card/invoice/biz/getselecttitleurl",
            json=InvoicebizgetselecttitleurlRequest(
                attach=attach, biz_name=biz_name
            ).to_payload(),
            result_processor=account_response_parser(
                InvoicebizgetselecttitleurlResponse
            ),
        )

    @validate_request
    def invoicebizgetusertitleurl(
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
    ) -> AccountResponse[InvoiceBizGetUserTitleUrlResponse]:
        """接口英文名：invoicebizgetusertitleurl

        该接口用于生成供用户确认并保存发票抬头的链接。

        :param title: 发票抬头，user_fill为0时必填。
        :type title: Optional[str]
        :param phone: 联系方式，必须是数字或“-”。
        :type phone: Optional[str]
        :param tax_no: 税号，必须是15-20位数字或者英文字母。
        :type tax_no: Optional[str]
        :param addr: 地址。
        :type addr: Optional[str]
        :param bank_type: 银行类型。
        :type bank_type: Optional[str]
        :param bank_no: 银行号码。
        :type bank_no: Optional[str]
        :param user_fill: 0:企业设置的抬头，1:用户自己填写抬头。
        :type user_fill: Optional[int]
        :param out_title_id: 开票码。
        :type out_title_id: Optional[str]
        :returns: InvoiceBizGetUserTitleUrlResponse 对象中的 url 表示用户确认链接。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[InvoiceBizGetUserTitleUrlResponse]

        适用账号：服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/invoice/name/api_invoicebizgetusertitleurl.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/name/api_invoicebizgetusertitleurl.md
        """
        return self._request(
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
            result_processor=account_response_parser(InvoiceBizGetUserTitleUrlResponse),
        )

    @validate_request
    def invoicescantitle(
        self, scan_text: str
    ) -> AccountResponse[InvoiceScanTitleResponse]:
        """接口英文名：invoicescantitle

        该接口用于解析用户出示的发票抬头二维码，获取对应的抬头信息。

        :param scan_text: 扫码获取的原始数据。
        :type scan_text: str
        :returns: InvoiceScanTitleResponse 对象，包含 title_type、title、phone、tax_no 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[InvoiceScanTitleResponse]

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/invoice/name/api_invoicescantitle.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/name/api_invoicescantitle.md
        """
        return self._request(
            "POST",
            "/card/invoice/scantitle",
            json=InvoiceScanTitleRequest(scan_text=scan_text).to_payload(),
            result_processor=account_response_parser(InvoiceScanTitleResponse),
        )
