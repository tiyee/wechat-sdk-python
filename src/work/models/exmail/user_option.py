"""企业微信邮箱用户选项的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse


class GetBody(TypedDict, total=False):
    """获取用户功能属性的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        type: 类型。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    type: Required[list[int]]


class GetResponse(StatusResponse):
    """获取用户功能属性的返回字段.

    Attributes:
        option: 选项。
    """

    option: JSONValue = Field(None, description="option")


class UpdateBody(TypedDict, total=False):
    """更改用户功能属性的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        option: 选项。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    option: JSONObject
