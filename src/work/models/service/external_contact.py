"""企业微信服务商客户联系的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONValue
from ....core.models import StatusResponse as StatusResponse


class FinishExternalUserIdMigrationBody(TypedDict, total=False):
    """设置迁移完成的 JSON 业务字段.

    Attributes:
        corp_id: 待获取的企业ID，协议字段 corpid，必填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]


class UnionIdToExternalUserId3rdBody(TypedDict, total=False):
    """unionid查询external_userid的 JSON 业务字段.

    Attributes:
        union_id: 微信开放平台用户标识。协议字段为 unionid。
        open_id: 用户 OpenID。协议字段为 openid。
        corp_id: 企业 ID。协议字段为 corpid。
    """

    union_id: Annotated[str, Field(alias="unionid")]
    open_id: Annotated[str, Field(alias="openid")]
    corp_id: Annotated[str, Field(alias="corpid")]


class UnionIdToExternalUserId3rdResponse(StatusResponse):
    """unionid查询external_userid的返回字段.

    Attributes:
        corp_id: 企业 ID。协议字段为 corpid。
        external_user_id: 外部联系人 ID。协议字段为 external_userid。
    """

    corp_id: JSONValue = Field(None, alias="corpid", description="corpid")
    external_user_id: JSONValue = Field(
        None, alias="external_userid", description="external_userid"
    )


FinishExternalUseridMigrationBody = FinishExternalUserIdMigrationBody


UnionidToExternalUserid3rdBody = UnionIdToExternalUserId3rdBody


UnionidToExternalUserid3rdResponse = UnionIdToExternalUserId3rdResponse
