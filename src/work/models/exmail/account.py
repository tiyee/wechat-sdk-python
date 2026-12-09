from typing import Annotated, Union

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import StatusResponse as StatusResponse


class ActEmailBody(TypedDict, total=False):
    """禁用/启用邮箱账号的 JSON 业务字段。"""

    user_id: Annotated[str, Field(alias="userid")]
    public_email_id: Annotated[Union[int, str], Field(alias="publicemail_id")]
    type: Required[int]
