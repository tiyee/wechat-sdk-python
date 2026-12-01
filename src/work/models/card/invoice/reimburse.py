from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetInvoiceInfoBody(TypedDict, total=False):
    """查询电子发票的 JSON 业务字段。"""

    card_id: Required[JSONValue]
    encrypt_code: Required[JSONValue]


class GetInvoiceInfoResponse(StatusResponse):
    """查询电子发票的返回字段。"""

    card_id: JSONValue = Field(None, description="card_id")
    begin_time: JSONValue = Field(None, description="begin_time")
    end_time: JSONValue = Field(None, description="end_time")
    open_id: JSONValue = Field(None, alias="openid", description="openid")
    type: JSONValue = Field(None, description="type")
    payee: JSONValue = Field(None, description="payee")
    detail: JSONValue = Field(None, description="detail")
    user_info: JSONValue = Field(None, description="user_info")


class GetInvoiceInfoBatchBody(TypedDict, total=False):
    """批量查询电子发票的 JSON 业务字段。"""

    item_list: Required[list[JSONValue]]


class GetInvoiceInfoBatchResponse(StatusResponse):
    """批量查询电子发票的返回字段。"""

    item_list: JSONValue = Field(None, description="item_list")


class UpdateInvoiceStatusBody(TypedDict, total=False):
    """更新发票状态的 JSON 业务字段。"""

    card_id: Required[JSONValue]
    encrypt_code: Required[JSONValue]
    reimburse_status: Required[JSONValue]


class UpdateStatusBatchBody(TypedDict, total=False):
    """批量更新发票状态的 JSON 业务字段。"""

    open_id: Required[Annotated[JSONValue, Field(alias="openid")]]
    reimburse_status: Required[JSONValue]
    invoice_list: Required[list[JSONValue]]


GetinvoiceinfoBody = GetInvoiceInfoBody
GetinvoiceinfoResponse = GetInvoiceInfoResponse
GetinvoiceinfobatchBody = GetInvoiceInfoBatchBody
GetinvoiceinfobatchResponse = GetInvoiceInfoBatchResponse
UpdateinvoicestatusBody = UpdateInvoiceStatusBody
UpdatestatusbatchBody = UpdateStatusBatchBody
