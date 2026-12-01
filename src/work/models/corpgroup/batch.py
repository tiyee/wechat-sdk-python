from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class ExternalUseridToPendingIdBody(TypedDict, total=False):
    """external_userid查询pending_id的 JSON 业务字段。"""

    chat_id: JSONValue
    external_userid: Required[list[JSONValue]]


class ExternalUseridToPendingIdResponse(StatusResponse):
    """external_userid查询pending_id的返回字段。"""

    result: JSONValue = Field(None, description="转换结果")
