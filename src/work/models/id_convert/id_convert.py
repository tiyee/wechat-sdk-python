"""企业微信身份标识转换的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse


class ApplyToUpgradeChatIdBody(TypedDict, total=False):
    """申请群ID的升级的 JSON 业务字段.

    Attributes:
        upgrade_time: 升级时间。
    """

    upgrade_time: Required[int]


class ChatIdBody(TypedDict, total=False):
    """客户群 ID 转换的 JSON 业务字段.

    Attributes:
        chat_id_list: 会话 ID 列表。
    """

    chat_id_list: Required[list[str]]


class ChatIdResponse(StatusResponse):
    """客户群 ID 转换的返回字段.

    Attributes:
        items: 转换结果。
        invalid_chat_id_list: 无法转换的群ID，包含不合法的群ID以及群主不在应用可见范围内的群ID。
    """

    items: Optional[list[JSONObject]] = Field(None, description="转换结果")
    invalid_chat_id_list: JSONValue = Field(
        None,
        description="无法转换的群ID，包含不合法的群ID以及群主不在应用可见范围内的群ID",
    )


class ConvertTmpExternalUserIdBody(TypedDict, total=False):
    """tmp_external_userid的转换的 JSON 业务字段.

    Attributes:
        business_type: 业务类型。
        user_type: 用户类型。
        tmp_external_user_id_list: 临时外部联系人 ID 列表。协议字段为 tmp_external_userid_list。
    """

    business_type: Required[int]
    user_type: Required[int]
    tmp_external_user_id_list: Required[
        Annotated[list[str], Field(alias="tmp_external_userid_list")]
    ]


class ConvertTmpExternalUserIdResponse(StatusResponse):
    """tmp_external_userid的转换的返回字段.

    Attributes:
        results: 转换成功的结果列表。
        invalid_tmp_external_user_id_list: 无法转换的tmp_external_userid。协议字段为 invalid_tmp_external_userid_list。
    """

    results: Optional[list[JSONObject]] = Field(None, description="转换成功的结果列表")
    invalid_tmp_external_user_id_list: Optional[list[str]] = Field(
        None,
        alias="invalid_tmp_external_userid_list",
        description="无法转换的tmp_external_userid",
    )


class ExternalTagIdBody(TypedDict, total=False):
    """客户标签ID的转换的 JSON 业务字段.

    Attributes:
        external_tag_id_list: 外部联系人标签 ID 列表。协议字段为 external_tagid_list。
    """

    external_tag_id_list: Required[
        Annotated[list[str], Field(alias="external_tagid_list")]
    ]


class ExternalTagIdResponse(StatusResponse):
    """客户标签ID的转换的返回字段.

    Attributes:
        external_tag_id: 外部标签标识。协议字段为 external_tagid。
        open_external_tag_id: 开放外部标签标识。协议字段为 open_external_tagid。
    """

    external_tag_id: JSONValue = Field(
        None, alias="external_tagid", description="external_tagid"
    )
    open_external_tag_id: JSONValue = Field(
        None, alias="open_external_tagid", description="open_external_tagid"
    )


class OpenKfIdBody(TypedDict, total=False):
    """微信客服ID的转换的 JSON 业务字段.

    Attributes:
        open_kf_id_list: 客服账号 ID 列表。协议字段为 open_kfid_list。
    """

    open_kf_id_list: Required[Annotated[list[str], Field(alias="open_kfid_list")]]


class OpenKfIdResponse(StatusResponse):
    """微信客服ID的转换的返回字段.

    Attributes:
        open_kf_id: 客服账号 ID。协议字段为 open_kfid。
        new_open_kf_id: 新开放客服标识。协议字段为 new_open_kfid。
    """

    open_kf_id: JSONValue = Field(None, alias="open_kfid", description="open_kfid")
    new_open_kf_id: JSONValue = Field(
        None, alias="new_open_kfid", description="new_open_kfid"
    )


class UnionIdToExternalUserIdBody(TypedDict, total=False):
    """unionid转换为第三方external_userid的 JSON 业务字段.

    Attributes:
        union_id: 微信开放平台用户标识。协议字段为 unionid。
        open_id: 用户 OpenID。协议字段为 openid。
        subject_type: 主体类型。
        mass_call_ticket: 群呼票据。
    """

    union_id: Required[Annotated[str, Field(alias="unionid")]]
    open_id: Required[Annotated[str, Field(alias="openid")]]
    subject_type: int
    mass_call_ticket: str


ApplyToUpgradeChatidBody = ApplyToUpgradeChatIdBody
ChatidBody = ChatIdBody
ChatidResponse = ChatIdResponse
ConvertTmpExternalUseridBody = ConvertTmpExternalUserIdBody
ConvertTmpExternalUseridResponse = ConvertTmpExternalUserIdResponse
ExternalTagidBody = ExternalTagIdBody
ExternalTagidResponse = ExternalTagIdResponse
OpenKfidBody = OpenKfIdBody
OpenKfidResponse = OpenKfIdResponse
UnionidToExternalUseridBody = UnionIdToExternalUserIdBody
