# Generated from src/official_account/api/invoice/auth.py by tools/generate_aio_api.py.
"""微信公众号 invoice/auth 接口。"""

from typing import Optional

from ....core.request import (
    JSON,
    parse_query,
    renamed_keywords,
    validate_request,
)
from ....core.responses import response_parser
from ...models.invoice.auth import (
    GetTicketParams,
    GetTicketResponse,
    InvoiceBizGetAuthDataRequest,
    InvoiceBizGetAuthDataResponse,
    InvoiceBizGetAuthUrlRequest,
    InvoiceBizGetAuthUrlResponse,
    InvoiceBizRejectInsertRequest,
    InvoiceBizSetAttrParams,
    InvoiceBizSetAttrRequest,
    InvoiceBizSetAttrResponse,
    StatusResponse,
)
from .._base import OfficialAccountAPI


class InvoiceAuthAPI(OfficialAccountAPI):
    @renamed_keywords(type="ticket_type")
    @validate_request
    async def get_ticket(self, *, ticket_type: str = "wx_card") -> GetTicketResponse:
        """接口英文名：getTicket

        该接口用于获取微信卡券签名所需的临时票据，用于发票授权。

        :param ticket_type: ticket 类型，jsapi 为 js-sdk 凭证。
        :type ticket_type: str
        :returns: GetTicketResponse 对象，包含 ticket、expires_in。
        :rtype: GetTicketResponse

        适用账号：服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/invoice/auth/api_getticket.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/auth/api_getticket.md
        财政电子票据页面：https://developers.weixin.qq.com/doc/service/api/invoice/FiscalReceipt/api_getticket.html
        财政电子票据 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/FiscalReceipt/api_getticket.md
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/ticket/getticket",
            params=parse_query(GetTicketParams, {"type": ticket_type}),
            result_processor=response_parser(GetTicketResponse),
        )

    @renamed_keywords(s_pappid="sp_app_id")
    @validate_request
    async def invoice_biz_get_auth_data(
        self, order_id: str, sp_app_id: str
    ) -> InvoiceBizGetAuthDataResponse:
        """接口英文名：invoiceBizGetAuthData

        该接口用于查询用户是否已为指定订单授权开票。

        :param order_id: 订单order_id。
        :type order_id: str
        :param sp_app_id: 财政局id。
        :type sp_app_id: str
        :returns: InvoiceBizGetAuthDataResponse 对象，包含 invoice_status、auth_time。
        :rtype: InvoiceBizGetAuthDataResponse

        适用账号：服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/invoice/auth/api_invoicebizgetauthdata.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/auth/api_invoicebizgetauthdata.md
        财政电子票据页面：https://developers.weixin.qq.com/doc/service/api/invoice/FiscalReceipt/api_invoicebizgetauthdata.html
        财政电子票据 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/FiscalReceipt/api_invoicebizgetauthdata.md
        """
        return await self._arequest(
            "POST",
            "/card/invoice/getauthdata",
            json=InvoiceBizGetAuthDataRequest(
                order_id=order_id, s_pappid=sp_app_id
            ).to_payload(),
            result_processor=response_parser(InvoiceBizGetAuthDataResponse),
        )

    @renamed_keywords(s_pappid="sp_app_id")
    @validate_request
    async def invoice_biz_reject_insert(
        self,
        sp_app_id: str,
        order_id: str,
        reason: str,
        *,
        url: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：invoicebizrejectinsert

        该接口用于拒绝指定订单的开票请求并告知用户原因。

        :param sp_app_id: 开票平台在微信上的标识，由开票平台告知商户。
        :type sp_app_id: str
        :param order_id: 订单 id。
        :type order_id: str
        :param reason: 商家解释拒绝开票的原因，如重复开票，抬头无效、已退货无法开票等。
        :type reason: str
        :param url: 跳转链接，引导用户进行下一步处理，如重新发起开票、重新填写抬头、展示订单情况等。
        :type url: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/invoice/auth/api_invoicebizrejectinsert.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/auth/api_invoicebizrejectinsert.md
        财政电子票据页面：https://developers.weixin.qq.com/doc/service/api/invoice/FiscalReceipt/api_invoicebizrejectinsert.html
        财政电子票据 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/FiscalReceipt/api_invoicebizrejectinsert.md
        """
        return await self._arequest(
            "POST",
            "/card/invoice/rejectinsert",
            json=InvoiceBizRejectInsertRequest(
                s_pappid=sp_app_id, order_id=order_id, reason=reason, url=url
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )


class AuthAPI(InvoiceAuthAPI):
    @renamed_keywords(type="authorization_type", s_pappid="sp_app_id")
    @validate_request
    async def invoice_biz_get_auth_url(
        self,
        sp_app_id: str,
        order_id: str,
        money: int,
        timestamp: int,
        source: str,
        ticket: str,
        authorization_type: int,
        *,
        redirect_url: Optional[str] = None,
    ) -> InvoiceBizGetAuthUrlResponse:
        """接口英文名：invoicebizgetauthurl

        该接口用于根据订单和开票平台信息获取用户开票授权页链接。

        :param sp_app_id: 开票平台在微信的标识号，商户需要找开票平台提供。
        :type sp_app_id: str
        :param order_id: 订单id，在商户内单笔开票请求的唯一识别号。
        :type order_id: str
        :param money: 订单金额，以分为单位。
        :type money: int
        :param timestamp: 时间戳。
        :type timestamp: int
        :param source: 开票来源，app：app开票，web：微信h5开票，wxa：小程序开发票，wap：普通网页开票。
        :type source: str
        :param ticket: 授权页ticket。
        :type ticket: str
        :param authorization_type: 授权类型，0：开票授权，1：填写字段开票授权，2：领票授权。
        :type authorization_type: int
        :param redirect_url: 授权成功后跳转页面。
        :type redirect_url: Optional[str]
        :returns: InvoiceBizGetAuthUrlResponse 对象中的 auth_url 表示授权链接。
        :rtype: InvoiceBizGetAuthUrlResponse

        适用账号：服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/invoice/auth/api_invoicebizgetauthurl.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/auth/api_invoicebizgetauthurl.md
        """
        return await self._arequest(
            "POST",
            "/card/invoice/getauthurl",
            json=InvoiceBizGetAuthUrlRequest(
                s_pappid=sp_app_id,
                order_id=order_id,
                money=money,
                timestamp=timestamp,
                source=source,
                redirect_url=redirect_url,
                ticket=ticket,
                type=authorization_type,
            ).to_payload(),
            result_processor=response_parser(InvoiceBizGetAuthUrlResponse),
        )

    @renamed_keywords(paymch_info="pay_mch_info")
    @validate_request
    async def invoice_biz_set_attr(
        self,
        action: str,
        *,
        auth_field: Optional[JSON] = None,
        pay_mch_info: Optional[JSON] = None,
        contact: Optional[JSON] = None,
    ) -> InvoiceBizSetAttrResponse:
        """接口英文名：invoicebizsetattr

        该接口用于查询或设置开票授权页和商户信息。

        :param action: 接口功能类型，需填写允许的 action，当为 get_auth_field、get_pay_mch 时，请求体为空（传JSON格式{}）。
        :type action: str
        :param auth_field: 授权页字段（set_auth_field使用）。

            - user_field（对象，授权页个人发票字段）
            - biz_field（对象，授权页单位发票字段）

        :type auth_field: Optional[JSON]
        :param pay_mch_info: 微信商户号与开票平台关系信息（set_pay_mch使用）。

            - mchid（str，微信支付商户号）
            - s_pappid（str，为该商户提供开票服务的开票平台 id ，由开票平台提供给商户）

        :type pay_mch_info: Optional[JSON]
        :param contact: 设置联系方式（set_contact）时提交的联系信息。

            - time_out（数值，开票超时时间）
            - phone（str，联系电话）

        :type contact: Optional[JSON]
        :returns: InvoiceBizSetAttrResponse 对象，包含 auth_field、pay_mch_info、contact。
        :rtype: InvoiceBizSetAttrResponse

        适用账号：服务号（可调用）。
        按 action 传对应的字段，查询操作发送空 JSON 对象。
        官方页面：https://developers.weixin.qq.com/doc/service/api/invoice/auth/api_invoicebizsetattr.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/invoice/auth/api_invoicebizsetattr.md
        """
        return await self._arequest(
            "POST",
            "/card/invoice/setbizattr",
            params=parse_query(InvoiceBizSetAttrParams, {"action": action}),
            json=InvoiceBizSetAttrRequest(
                auth_field=auth_field, paymch_info=pay_mch_info, contact=contact
            ).to_payload(),
            result_processor=response_parser(InvoiceBizSetAttrResponse),
        )
