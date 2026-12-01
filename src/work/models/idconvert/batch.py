from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class ExternalUseridToPendingIdBody(TypedDict, total=False):
    """external_userid查询pending_id的 JSON 业务字段。"""

    chat_id: JSONValue
    external_userid: Required[list[JSONValue]]


class ExternalUseridToPendingIdResponse(StatusResponse):
    """external_userid查询pending_id的返回字段。"""

    external_userid: JSONValue = Field(None, description="该企业的外部联系人ID")
    pending_id: JSONValue = Field(
        None,
        description="该微信账号还未成为企业客户时，unionid_to_external_userid接口返回的临时外部联系人ID",
    )
