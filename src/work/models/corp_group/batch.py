from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class ExternalUserIdToPendingIdBody(TypedDict, total=False):
    """external_userid查询pending_id的 JSON 业务字段。"""

    chat_id: JSONValue
    external_user_id: Required[
        Annotated[list[JSONValue], Field(alias="external_userid")]
    ]


class ExternalUserIdToPendingIdResponse(StatusResponse):
    """external_userid查询pending_id的返回字段。"""

    result: JSONValue = Field(None, description="转换结果")


ExternalUseridToPendingIdBody = ExternalUserIdToPendingIdBody
ExternalUseridToPendingIdResponse = ExternalUserIdToPendingIdResponse
