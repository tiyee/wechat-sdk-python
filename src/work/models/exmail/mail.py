from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class GetNewcountBody(TypedDict, total=False):
    """获取邮件未读数的 JSON 业务字段。"""

    userid: Required[JSONValue]


class GetNewcountResponse(StatusResponse):
    """获取邮件未读数的返回字段。"""

    count: JSONValue = Field(None, description="成员邮箱中邮件未读数")
