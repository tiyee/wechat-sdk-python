from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class ApplyToUpgradeChatIdBody(TypedDict, total=False):
    """申请群ID的升级的 JSON 业务字段。"""

    upgrade_time: Required[int]


class ChatIdBody(TypedDict, total=False):
    """客户群 ID 转换的 JSON 业务字段。"""

    chat_id_list: Required[list[JSONValue]]


class ChatIdResponse(StatusResponse):
    """客户群 ID 转换的返回字段。"""

    items: Optional[list[JSONObject]] = Field(None, description="转换结果")
    invalid_chat_id_list: JSONValue = Field(
        None,
        description="无法转换的群ID，包含不合法的群ID以及群主不在应用可见范围内的群ID",
    )


class ConvertTmpExternalUserIdBody(TypedDict, total=False):
    """tmp_external_userid的转换的 JSON 业务字段。"""

    business_type: Required[int]
    user_type: Required[int]
    tmp_external_user_id_list: Required[
        Annotated[list[str], Field(alias="tmp_external_userid_list")]
    ]


class ConvertTmpExternalUserIdResponse(StatusResponse):
    """tmp_external_userid的转换的返回字段。"""

    results: Optional[list[JSONObject]] = Field(None, description="转换成功的结果列表")
    invalid_tmp_external_user_id_list: Optional[list[str]] = Field(
        None,
        alias="invalid_tmp_external_userid_list",
        description="无法转换的tmp_external_userid",
    )


class ExternalTagIdBody(TypedDict, total=False):
    """客户标签ID的转换的 JSON 业务字段。"""

    external_tag_id_list: Required[
        Annotated[list[JSONValue], Field(alias="external_tagid_list")]
    ]


class ExternalTagIdResponse(StatusResponse):
    """客户标签ID的转换的返回字段。"""

    external_tag_id: JSONValue = Field(
        None, alias="external_tagid", description="external_tagid"
    )
    open_external_tag_id: JSONValue = Field(
        None, alias="open_external_tagid", description="open_external_tagid"
    )


class OpenKfIdBody(TypedDict, total=False):
    """微信客服ID的转换的 JSON 业务字段。"""

    open_kf_id_list: Required[Annotated[list[JSONValue], Field(alias="open_kfid_list")]]


class OpenKfIdResponse(StatusResponse):
    """微信客服ID的转换的返回字段。"""

    open_kf_id: JSONValue = Field(None, alias="open_kfid", description="open_kfid")
    new_open_kf_id: JSONValue = Field(
        None, alias="new_open_kfid", description="new_open_kfid"
    )


class UnionIdToExternalUserIdBody(TypedDict, total=False):
    """unionid转换为第三方external_userid的 JSON 业务字段。"""

    union_id: Required[Annotated[JSONValue, Field(alias="unionid")]]
    open_id: Required[Annotated[JSONValue, Field(alias="openid")]]
    subject_type: JSONValue
    mass_call_ticket: JSONValue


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
