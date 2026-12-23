"""企业微信客户联系离职继承的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONValue, StatusResponse


class TransferCustomerBody(TypedDict, total=False):
    """分配离职成员的客户的 JSON 业务字段.

    Attributes:
        handover_user_id: 移交人用户 ID。协议字段为 handover_userid。
        takeover_user_id: 接管人用户 ID。协议字段为 takeover_userid。
        external_user_id: 外部联系人 ID。协议字段为 external_userid。
    """

    handover_user_id: Required[Annotated[str, Field(alias="handover_userid")]]
    takeover_user_id: Required[Annotated[str, Field(alias="takeover_userid")]]
    external_user_id: Required[Annotated[list[str], Field(alias="external_userid")]]


class TransferCustomerResponse(StatusResponse):
    """分配离职成员的客户的返回字段.

    Attributes:
        customer: 客户。
    """

    customer: JSONValue = Field(None, description="customer")


class TransferResultBody(TypedDict, total=False):
    """查询客户接替状态的 JSON 业务字段.

    Attributes:
        handover_user_id: 移交人用户 ID。协议字段为 handover_userid。
        takeover_user_id: 接管人用户 ID。协议字段为 takeover_userid。
        cursor: 分页游标。
    """

    handover_user_id: Required[Annotated[str, Field(alias="handover_userid")]]
    takeover_user_id: Required[Annotated[str, Field(alias="takeover_userid")]]
    cursor: str


class TransferResultResponse(StatusResponse):
    """查询客户接替状态的返回字段.

    Attributes:
        customer: 客户。
        next_cursor: 下个分页的起始cursor。
    """

    customer: JSONValue = Field(None, description="customer")
    next_cursor: JSONValue = Field(None, description="下个分页的起始cursor")
