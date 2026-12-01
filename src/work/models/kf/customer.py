from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class BatchGetBody(TypedDict, total=False):
    """获取客户基础信息的 JSON 业务字段。"""

    external_user_id_list: Required[
        Annotated[list[JSONValue], Field(alias="external_userid_list")]
    ]
    need_enter_session_context: JSONValue


class BatchGetResponse(StatusResponse):
    """获取客户基础信息的返回字段。"""

    customer_list: JSONValue = Field(None, description="返回结果")
    invalid_external_user_id: JSONValue = Field(
        None, alias="invalid_external_userid", description="invalid_external_userid"
    )


class CancelUpgradeServiceBody(TypedDict, total=False):
    """为客户取消推荐的 JSON 业务字段。"""

    open_kf_id: Required[Annotated[JSONValue, Field(alias="open_kfid")]]
    external_user_id: Required[Annotated[JSONValue, Field(alias="external_userid")]]


class GetUpgradeServiceConfigResponse(StatusResponse):
    """获取配置的专员与客户群的返回字段。"""

    member_range: Optional[JSONObject] = Field(None, description="专员服务配置范围")
    group_chat_range: Optional[JSONObject] = Field(
        None, alias="groupchat_range", description="客户群配置范围"
    )


class UpgradeServiceBody(TypedDict, total=False):
    """为客户升级为专员或客户群服务的 JSON 业务字段。"""

    open_kf_id: Required[Annotated[JSONValue, Field(alias="open_kfid")]]
    external_user_id: Required[Annotated[JSONValue, Field(alias="external_userid")]]
    type: Required[JSONValue]
    member: JSONObject
    group_chat: Annotated[JSONObject, Field(alias="groupchat")]


BatchgetBody = BatchGetBody
BatchgetResponse = BatchGetResponse
