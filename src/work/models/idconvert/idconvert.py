from typing import Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class ApplyToUpgradeChatidBody(TypedDict, total=False):
    """申请群ID的升级的 JSON 业务字段。"""

    upgrade_time: Required[int]


class ChatidBody(TypedDict, total=False):
    """客户群 ID 转换的 JSON 业务字段。"""

    chat_id_list: Required[list[JSONValue]]


class ChatidResponse(StatusResponse):
    """客户群 ID 转换的返回字段。"""

    items: Optional[list[JSONObject]] = Field(None, description="转换结果")
    invalid_chat_id_list: JSONValue = Field(
        None,
        description="无法转换的群ID，包含不合法的群ID以及群主不在应用可见范围内的群ID",
    )


class ConvertTmpExternalUseridBody(TypedDict, total=False):
    """tmp_external_userid的转换的 JSON 业务字段。"""

    business_type: Required[int]
    user_type: Required[int]
    tmp_external_userid_list: Required[list[str]]


class ConvertTmpExternalUseridResponse(StatusResponse):
    """tmp_external_userid的转换的返回字段。"""

    results: Optional[list[JSONObject]] = Field(None, description="转换成功的结果列表")
    invalid_tmp_external_userid_list: Optional[list[str]] = Field(
        None, description="无法转换的tmp_external_userid"
    )


class ExternalTagidBody(TypedDict, total=False):
    """客户标签ID的转换的 JSON 业务字段。"""

    external_tagid_list: Required[list[JSONValue]]


class ExternalTagidResponse(StatusResponse):
    """客户标签ID的转换的返回字段。"""

    external_tagid: JSONValue = Field(None, description="external_tagid")
    open_external_tagid: JSONValue = Field(None, description="open_external_tagid")


class OpenKfidBody(TypedDict, total=False):
    """微信客服ID的转换的 JSON 业务字段。"""

    open_kfid_list: Required[list[JSONValue]]


class OpenKfidResponse(StatusResponse):
    """微信客服ID的转换的返回字段。"""

    open_kfid: JSONValue = Field(None, description="open_kfid")
    new_open_kfid: JSONValue = Field(None, description="new_open_kfid")


class UnionidToExternalUseridBody(TypedDict, total=False):
    """unionid转换为第三方external_userid的 JSON 业务字段。"""

    unionid: Required[JSONValue]
    openid: Required[JSONValue]
    subject_type: JSONValue
    mass_call_ticket: JSONValue
