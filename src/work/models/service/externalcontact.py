from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class FinishExternalUseridMigrationBody(TypedDict, total=False):
    """设置迁移完成的 JSON 业务字段。"""

    corpid: Required[JSONValue]


class UnionidToExternalUserid3rdBody(TypedDict, total=False):
    """unionid查询external_userid的 JSON 业务字段。"""

    unionid: JSONValue
    openid: JSONValue
    corpid: JSONValue


class UnionidToExternalUserid3rdResponse(StatusResponse):
    """unionid查询external_userid的返回字段。"""

    corpid: JSONValue = Field(None, description="corpid")
    external_userid: JSONValue = Field(None, description="external_userid")
