from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetBody(TypedDict, total=False):
    """获取用户功能属性的 JSON 业务字段。"""

    user_id: Required[Annotated[str, Field(alias="userid")]]
    type: Required[list[JSONValue]]


class GetResponse(StatusResponse):
    """获取用户功能属性的返回字段。"""

    option: JSONValue = Field(None, description="option")


class UpdateBody(TypedDict, total=False):
    """更改用户功能属性的 JSON 业务字段。"""

    user_id: Required[Annotated[str, Field(alias="userid")]]
    option: JSONObject
