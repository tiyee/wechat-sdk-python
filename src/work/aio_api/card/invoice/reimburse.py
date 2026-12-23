# Generated from src/work/api/card/invoice/reimburse.py by tools/generate_aio_api.py.
"""企业微信发票报销接口."""

from typing_extensions import Unpack

from .....core.models import StatusResponse
from .....core.responses import response_parser
from ....models.card.invoice.reimburse import (
    GetInvoiceInfoBatchBody,
    GetInvoiceInfoBatchResponse,
    GetInvoiceInfoBody,
    GetInvoiceInfoResponse,
    UpdateInvoiceStatusBody,
    UpdateStatusBatchBody,
)
from ... import WorkAPI


class ReimburseAPI(WorkAPI):
    """企业微信发票报销接口."""

    async def get_invoice_info(
        self, **fields: Unpack[GetInvoiceInfoBody]
    ) -> GetInvoiceInfoResponse:
        """接口英文名：getinvoiceinfo.

        该接口用于查询电子发票。

        Args:
            **fields (Unpack[GetInvoiceInfoBody]): 必填参数为 card_id、encrypt_code。按 GetInvoiceInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetInvoiceInfoResponse: 包含 card_id、begin_time、end_time、open_id 等业务字段。

        Notes:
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
        """接口英文名：getinvoiceinfobatch.

        该接口用于批量查询电子发票。

        Args:
            **fields (Unpack[GetInvoiceInfoBatchBody]): 必填参数为 item_list。按 GetInvoiceInfoBatchBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetInvoiceInfoBatchResponse: 包含 item_list。

        Notes:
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
        """接口英文名：updateinvoicestatus.

        该接口用于更新发票状态。

        Args:
            **fields (Unpack[UpdateInvoiceStatusBody]): 必填参数为 card_id、encrypt_code、reimburse_status。按 UpdateInvoiceStatusBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：updatestatusbatch.

        该接口用于批量更新发票状态。

        Args:
            **fields (Unpack[UpdateStatusBatchBody]): 必填参数为 open_id、reimburse_status、invoice_list。按 UpdateStatusBatchBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
