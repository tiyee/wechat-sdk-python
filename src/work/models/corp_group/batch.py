"""企业微信上下游批量操作的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONValue, StatusResponse


class ExternalUserIdToPendingIdBody(TypedDict, total=False):
    """external_userid查询pending_id的 JSON 业务字段.

    Attributes:
        chat_id: 会话 ID。
        external_user_id: 外部联系人 ID。协议字段为 external_userid。
    """

    chat_id: str
    external_user_id: Required[Annotated[list[str], Field(alias="external_userid")]]


class ExternalUserIdToPendingIdResponse(StatusResponse):
    """external_userid查询pending_id的返回字段.

    Attributes:
        result: 转换结果。
    """

    result: JSONValue = Field(None, description="转换结果")


ExternalUseridToPendingIdBody = ExternalUserIdToPendingIdBody
ExternalUseridToPendingIdResponse = ExternalUserIdToPendingIdResponse
