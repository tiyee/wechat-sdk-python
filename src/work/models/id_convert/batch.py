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

    external_user_id: JSONValue = Field(
        None, alias="external_userid", description="该企业的外部联系人ID"
    )
    pending_id: JSONValue = Field(
        None,
        description="该微信账号还未成为企业客户时，unionid_to_external_userid接口返回的临时外部联系人ID",
    )


ExternalUseridToPendingIdBody = ExternalUserIdToPendingIdBody
ExternalUseridToPendingIdResponse = ExternalUserIdToPendingIdResponse
