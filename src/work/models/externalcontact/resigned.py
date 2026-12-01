from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class TransferCustomerBody(TypedDict, total=False):
    """分配离职成员的客户的 JSON 业务字段。"""

    handover_userid: Required[JSONValue]
    takeover_userid: Required[JSONValue]
    external_userid: Required[list[JSONValue]]


class TransferCustomerResponse(StatusResponse):
    """分配离职成员的客户的返回字段。"""

    customer: JSONValue = Field(None, description="customer")


class TransferResultBody(TypedDict, total=False):
    """查询客户接替状态的 JSON 业务字段。"""

    handover_userid: Required[JSONValue]
    takeover_userid: Required[JSONValue]
    cursor: JSONValue


class TransferResultResponse(StatusResponse):
    """查询客户接替状态的返回字段。"""

    customer: JSONValue = Field(None, description="customer")
    next_cursor: JSONValue = Field(None, description="下个分页的起始cursor")
