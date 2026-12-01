from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.card.invoice.reimburse import (
    GetinvoiceinfobatchBody,
    GetinvoiceinfobatchResponse,
    GetinvoiceinfoBody,
    GetinvoiceinfoResponse,
    UpdateinvoicestatusBody,
    UpdatestatusbatchBody,
)


class ReimburseAPI(WorkAPI):
    def get_invoice_info(
        self, **fields: Unpack[GetinvoiceinfoBody]
    ) -> GetinvoiceinfoResponse:
        """接口英文名：getinvoiceinfo

        该接口用于查询电子发票。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetinvoiceinfoBody]
        :returns: GetinvoiceinfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetinvoiceinfoResponse

        https://developer.work.weixin.qq.com/document/path/90284
        """
        return self._request(
            "POST",
            "/cgi-bin/card/invoice/reimburse/getinvoiceinfo",
            json=self._checked_body(GetinvoiceinfoBody, fields),
            result_processor=response_parser(GetinvoiceinfoResponse),
        )

    def get_invoice_info_batch(
        self, **fields: Unpack[GetinvoiceinfobatchBody]
    ) -> GetinvoiceinfobatchResponse:
        """接口英文名：getinvoiceinfobatch

        该接口用于批量查询电子发票。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetinvoiceinfobatchBody]
        :returns: GetinvoiceinfobatchResponse 对象，保留微信返回的业务字段。
        :rtype: GetinvoiceinfobatchResponse

        https://developer.work.weixin.qq.com/document/path/90287
        """
        return self._request(
            "POST",
            "/cgi-bin/card/invoice/reimburse/getinvoiceinfobatch",
            json=self._checked_body(GetinvoiceinfobatchBody, fields),
            result_processor=response_parser(GetinvoiceinfobatchResponse),
        )

    def update_invoice_status(
        self, **fields: Unpack[UpdateinvoicestatusBody]
    ) -> StatusResponse:
        """接口英文名：updateinvoicestatus

        该接口用于更新发票状态。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateinvoicestatusBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90285
        """
        return self._request(
            "POST",
            "/cgi-bin/card/invoice/reimburse/updateinvoicestatus",
            json=self._checked_body(UpdateinvoicestatusBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def update_status_batch(
        self, **fields: Unpack[UpdatestatusbatchBody]
    ) -> StatusResponse:
        """接口英文名：updatestatusbatch

        该接口用于批量更新发票状态。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdatestatusbatchBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90286
        """
        return self._request(
            "POST",
            "/cgi-bin/card/invoice/reimburse/updatestatusbatch",
            json=self._checked_body(UpdatestatusbatchBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    getinvoiceinfo = get_invoice_info
    getinvoiceinfobatch = get_invoice_info_batch
    updateinvoicestatus = update_invoice_status
    updatestatusbatch = update_status_batch
