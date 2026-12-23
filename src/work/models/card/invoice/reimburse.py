"""企业微信发票报销的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from .....core.models import JSONObject, JSONValue
from .....core.models import StatusResponse as StatusResponse


class GetInvoiceInfoBody(TypedDict, total=False):
    """查询电子发票的 JSON 业务字段.

    Attributes:
        card_id: 卡券 ID。
        encrypt_code: 加密码。
    """

    card_id: Required[str]
    encrypt_code: Required[str]


class GetInvoiceInfoResponse(StatusResponse):
    """查询电子发票的返回字段.

    Attributes:
        card_id: 卡券 ID。
        begin_time: 开始时间。
        end_time: 结束时间。
        open_id: 用户 OpenID。协议字段为 openid。
        type: 类型。
        payee: 收款方。
        detail: 详情。
        user_info: 用户信息。
    """

    card_id: JSONValue = Field(None, description="card_id")
    begin_time: JSONValue = Field(None, description="begin_time")
    end_time: JSONValue = Field(None, description="end_time")
    open_id: JSONValue = Field(None, alias="openid", description="openid")
    type: JSONValue = Field(None, description="type")
    payee: JSONValue = Field(None, description="payee")
    detail: JSONValue = Field(None, description="detail")
    user_info: JSONValue = Field(None, description="user_info")


class GetInvoiceInfoBatchBody(TypedDict, total=False):
    """批量查询电子发票的 JSON 业务字段.

    Attributes:
        item_list: 条目列表。
    """

    item_list: Required[list[JSONObject]]


class GetInvoiceInfoBatchResponse(StatusResponse):
    """批量查询电子发票的返回字段.

    Attributes:
        item_list: 条目列表。
    """

    item_list: JSONValue = Field(None, description="item_list")


class UpdateInvoiceStatusBody(TypedDict, total=False):
    """更新发票状态的 JSON 业务字段.

    Attributes:
        card_id: 卡券 ID。
        encrypt_code: 加密码。
        reimburse_status: 报销状态。
    """

    card_id: Required[str]
    encrypt_code: Required[str]
    reimburse_status: Required[str]


class UpdateStatusBatchBody(TypedDict, total=False):
    """批量更新发票状态的 JSON 业务字段.

    Attributes:
        open_id: 用户 OpenID。协议字段为 openid。
        reimburse_status: 报销状态。
        invoice_list: 发票列表。
    """

    open_id: Required[Annotated[str, Field(alias="openid")]]
    reimburse_status: Required[str]
    invoice_list: Required[list[JSONObject]]


GetinvoiceinfoBody = GetInvoiceInfoBody
GetinvoiceinfoResponse = GetInvoiceInfoResponse
GetinvoiceinfobatchBody = GetInvoiceInfoBatchBody
GetinvoiceinfobatchResponse = GetInvoiceInfoBatchResponse
UpdateinvoicestatusBody = UpdateInvoiceStatusBody
UpdatestatusbatchBody = UpdateStatusBatchBody
