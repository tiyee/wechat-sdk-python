from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class TransferCustomerBody(TypedDict, total=False):
    """分配离职成员的客户的 JSON 业务字段。"""

    handover_user_id: Required[Annotated[JSONValue, Field(alias="handover_userid")]]
    takeover_user_id: Required[Annotated[JSONValue, Field(alias="takeover_userid")]]
    external_user_id: Required[
        Annotated[list[JSONValue], Field(alias="external_userid")]
    ]


class TransferCustomerResponse(StatusResponse):
    """分配离职成员的客户的返回字段。"""

    customer: JSONValue = Field(None, description="customer")


class TransferResultBody(TypedDict, total=False):
    """查询客户接替状态的 JSON 业务字段。"""

    handover_user_id: Required[Annotated[JSONValue, Field(alias="handover_userid")]]
    takeover_user_id: Required[Annotated[JSONValue, Field(alias="takeover_userid")]]
    cursor: JSONValue


class TransferResultResponse(StatusResponse):
    """查询客户接替状态的返回字段。"""

    customer: JSONValue = Field(None, description="customer")
    next_cursor: JSONValue = Field(None, description="下个分页的起始cursor")
