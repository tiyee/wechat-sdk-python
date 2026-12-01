from typing import Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class BatchgetBody(TypedDict, total=False):
    """获取客户基础信息的 JSON 业务字段。"""

    external_userid_list: Required[list[JSONValue]]
    need_enter_session_context: JSONValue


class BatchgetResponse(StatusResponse):
    """获取客户基础信息的返回字段。"""

    customer_list: JSONValue = Field(None, description="返回结果")
    invalid_external_userid: JSONValue = Field(
        None, description="invalid_external_userid"
    )


class CancelUpgradeServiceBody(TypedDict, total=False):
    """为客户取消推荐的 JSON 业务字段。"""

    open_kfid: Required[JSONValue]
    external_userid: Required[JSONValue]


class GetUpgradeServiceConfigResponse(StatusResponse):
    """获取配置的专员与客户群的返回字段。"""

    member_range: Optional[JSONObject] = Field(None, description="专员服务配置范围")
    groupchat_range: Optional[JSONObject] = Field(None, description="客户群配置范围")


class UpgradeServiceBody(TypedDict, total=False):
    """为客户升级为专员或客户群服务的 JSON 业务字段。"""

    open_kfid: Required[JSONValue]
    external_userid: Required[JSONValue]
    type: Required[JSONValue]
    member: JSONObject
    groupchat: JSONObject
