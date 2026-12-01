from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class FinishExternalUseridMigrationBody(TypedDict, total=False):
    """设置迁移完成的 JSON 业务字段。"""

    corp_id: Required[Annotated[JSONValue, Field(alias="corpid")]]


class UnionidToExternalUserid3rdBody(TypedDict, total=False):
    """unionid查询external_userid的 JSON 业务字段。"""

    union_id: Annotated[JSONValue, Field(alias="unionid")]
    open_id: Annotated[JSONValue, Field(alias="openid")]
    corp_id: Annotated[JSONValue, Field(alias="corpid")]


class UnionidToExternalUserid3rdResponse(StatusResponse):
    """unionid查询external_userid的返回字段。"""

    corp_id: JSONValue = Field(None, alias="corpid", description="corpid")
    external_user_id: JSONValue = Field(
        None, alias="external_userid", description="external_userid"
    )
