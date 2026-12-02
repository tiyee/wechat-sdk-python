# Generated from src/work/api/card/invoice/reimburse.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.card.invoice.reimburse import (
    GetInvoiceInfoBatchBody,
    GetInvoiceInfoBatchResponse,
    GetInvoiceInfoBody,
    GetInvoiceInfoResponse,
    UpdateInvoiceStatusBody,
    UpdateStatusBatchBody,
)


class ReimburseAPI(WorkAPI):
    async def get_invoice_info(
        self, **fields: Unpack[GetInvoiceInfoBody]
    ) -> GetInvoiceInfoResponse:
        """接口英文名：getinvoiceinfo

        该接口用于查询电子发票。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetInvoiceInfoBody]
        :returns: GetInvoiceInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetInvoiceInfoResponse

        https://developer.work.weixin.qq.com/document/path/90284
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/card/invoice/reimburse/getinvoiceinfo",
            json=self._checked_body(GetInvoiceInfoBody, fields),
            result_processor=response_parser(GetInvoiceInfoResponse),
        )

    async def get_invoice_info_batch(
        self, **fields: Unpack[GetInvoiceInfoBatchBody]
    ) -> GetInvoiceInfoBatchResponse:
        """接口英文名：getinvoiceinfobatch

        该接口用于批量查询电子发票。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetInvoiceInfoBatchBody]
        :returns: GetInvoiceInfoBatchResponse 对象，保留微信返回的业务字段。
        :rtype: GetInvoiceInfoBatchResponse

        https://developer.work.weixin.qq.com/document/path/90287
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/card/invoice/reimburse/getinvoiceinfobatch",
            json=self._checked_body(GetInvoiceInfoBatchBody, fields),
            result_processor=response_parser(GetInvoiceInfoBatchResponse),
        )

    async def update_invoice_status(
        self, **fields: Unpack[UpdateInvoiceStatusBody]
    ) -> StatusResponse:
        """接口英文名：updateinvoicestatus

        该接口用于更新发票状态。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateInvoiceStatusBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90285
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/card/invoice/reimburse/updateinvoicestatus",
            json=self._checked_body(UpdateInvoiceStatusBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def update_status_batch(
        self, **fields: Unpack[UpdateStatusBatchBody]
    ) -> StatusResponse:
        """接口英文名：updatestatusbatch

        该接口用于批量更新发票状态。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateStatusBatchBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90286
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/card/invoice/reimburse/updatestatusbatch",
            json=self._checked_body(UpdateStatusBatchBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    getinvoiceinfo = get_invoice_info
    getinvoiceinfobatch = get_invoice_info_batch
    updateinvoicestatus = update_invoice_status
    updatestatusbatch = update_status_batch
