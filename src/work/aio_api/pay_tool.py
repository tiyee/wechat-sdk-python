# Generated from src/work/api/pay_tool.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from ...core.models import JSONValue, StatusResponse
from ...core.request import renamed_keywords, validate_request
from ...core.responses import response_parser
from .._field_names import wire_body
from ..models.pay_tool import (
    GetInvoiceListBody,
    GetInvoiceListResponse,
    GetOrderDetailResponse,
    GetOrderListBody,
    GetOrderListResponse,
    MarkInvoiceStatusRequestBody,
    OpenOrderBody,
    OpenOrderResponse,
    OrderIdBody,
)
from . import WorkAPI


class PayToolAPI(WorkAPI):
    async def close_order(self, **fields: Unpack[OrderIdBody]) -> StatusResponse:
        """接口英文名：close_order

        该接口用于取消收款订单。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[OrderIdBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98046
        """
        self.client._require_role("provider")
        return await self._arequest(
            "POST",
            "/cgi-bin/paytool/close_order",
            json=self.client._sign_order(self._checked_body(OrderIdBody, fields)),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    async def get_invoice_list(
        self, **fields: Unpack[GetInvoiceListBody]
    ) -> GetInvoiceListResponse:
        """接口英文名：get_invoice_list

        该接口用于获取发票列表。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[GetInvoiceListBody]
        :returns: GetInvoiceListResponse 对象，保留微信返回的业务字段。
        :rtype: GetInvoiceListResponse

        https://developer.work.weixin.qq.com/document/path/99436
        """
        if (fields.get("start_time") is None) != (fields.get("end_time") is None):
            raise ValueError("Provide start_time and end_time together")
        return await self._arequest(
            "POST",
            "/cgi-bin/paytool/get_invoice_list",
            json=self._checked_body(GetInvoiceListBody, fields),
            credential="provider",
            result_processor=response_parser(GetInvoiceListResponse),
        )

    async def get_order_detail(
        self, **fields: Unpack[OrderIdBody]
    ) -> GetOrderDetailResponse:
        """接口英文名：get_order_detail

        该接口用于获取收款订单详情。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[OrderIdBody]
        :returns: GetOrderDetailResponse 对象，保留微信返回的业务字段。
        :rtype: GetOrderDetailResponse

        https://developer.work.weixin.qq.com/document/path/98054
        """
        self.client._require_role("provider")
        return await self._arequest(
            "POST",
            "/cgi-bin/paytool/get_order_detail",
            json=self.client._sign_order(self._checked_body(OrderIdBody, fields)),
            credential="provider",
            result_processor=response_parser(GetOrderDetailResponse),
        )

    async def get_order_list(
        self, **fields: Unpack[GetOrderListBody]
    ) -> GetOrderListResponse:
        """接口英文名：get_order_list

        该接口用于获取收款订单列表。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[GetOrderListBody]
        :returns: GetOrderListResponse 对象，保留微信返回的业务字段。
        :rtype: GetOrderListResponse

        https://developer.work.weixin.qq.com/document/path/98053
        """
        self.client._require_role("provider")
        return await self._arequest(
            "POST",
            "/cgi-bin/paytool/get_order_list",
            json=self.client._sign_order(self._checked_body(GetOrderListBody, fields)),
            credential="provider",
            result_processor=response_parser(GetOrderListResponse),
        )

    @renamed_keywords(oper_userid="oper_user_id")
    @validate_request
    async def mark_invoice_status(
        self,
        *,
        order_id: str,
        oper_user_id: str,
        invoice_status: int,
        invoice_note: str,
        **fields: JSONValue,
    ) -> StatusResponse:
        """接口英文名：mark_invoice_status

        该接口用于标记订单的开票状态。

        :param order_id: 订单号。
        :type order_id: str
        :param oper_user_id: 有发票管理权限的操作人。
        :type oper_user_id: str
        :param invoice_status: 1 表示已寄纸质发票，2 表示已发电子发票，3 表示取消开票。
        :type invoice_status: int
        :param invoice_note: 开票备注。
        :type invoice_note: str

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/99437
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/paytool/mark_invoice_status",
            json=self._checked_body(
                MarkInvoiceStatusRequestBody,
                {
                    "order_id": order_id,
                    "oper_user_id": oper_user_id,
                    "invoice_status": invoice_status,
                    "invoice_note": invoice_note,
                    **fields,
                },
            ),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    async def open_order(self, **fields: Unpack[OpenOrderBody]) -> OpenOrderResponse:
        """接口英文名：open_order

        该接口用于创建收款订单。

        :param fields: 收款订单的业务参数，商品明细字典使用微信协议字段名。
        :type fields: Unpack[OpenOrderBody]
        :returns: OpenOrderResponse 对象，保留微信返回的业务字段。
        :rtype: OpenOrderResponse

        https://developer.work.weixin.qq.com/document/path/98045
        """
        self.client._require_role("provider")
        return await self._arequest(
            "POST",
            "/cgi-bin/paytool/open_order",
            json=self.client._sign_order(wire_body(OpenOrderBody, fields)),
            credential="provider",
            result_processor=response_parser(OpenOrderResponse),
        )


PaytoolAPI = PayToolAPI
