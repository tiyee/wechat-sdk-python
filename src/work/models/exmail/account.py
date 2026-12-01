from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class ActEmailBody(TypedDict, total=False):
    """禁用/启用邮箱账号的 JSON 业务字段。"""

    user_id: Annotated[JSONValue, Field(alias="userid")]
    public_email_id: Annotated[JSONValue, Field(alias="publicemail_id")]
    type: Required[JSONValue]
