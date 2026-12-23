"""企业微信客服的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse


class BatchGetBody(TypedDict, total=False):
    """获取客户基础信息的 JSON 业务字段.

    Attributes:
        external_user_id_list: 外部联系人 ID 列表。协议字段为 external_userid_list。
        need_enter_session_context: 是否进入会话上下文。
    """

    external_user_id_list: Required[
        Annotated[list[str], Field(alias="external_userid_list")]
    ]
    need_enter_session_context: int


class BatchGetResponse(StatusResponse):
    """获取客户基础信息的返回字段.

    Attributes:
        customer_list: 返回结果。
        invalid_external_user_id: 无效外部用户标识。协议字段为 invalid_external_userid。
    """

    customer_list: JSONValue = Field(None, description="返回结果")
    invalid_external_user_id: JSONValue = Field(
        None, alias="invalid_external_userid", description="invalid_external_userid"
    )


class CancelUpgradeServiceBody(TypedDict, total=False):
    """为客户取消推荐的 JSON 业务字段.

    Attributes:
        open_kf_id: 客服账号 ID。协议字段为 open_kfid。
        external_user_id: 外部联系人 ID。协议字段为 external_userid。
    """

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]
    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]


class GetUpgradeServiceConfigResponse(StatusResponse):
    """获取配置的专员与客户群的返回字段.

    Attributes:
        member_range: 专员服务配置范围。
        group_chat_range: 客户群配置范围。协议字段为 groupchat_range。
    """

    member_range: Optional[JSONObject] = Field(None, description="专员服务配置范围")
    group_chat_range: Optional[JSONObject] = Field(
        None, alias="groupchat_range", description="客户群配置范围"
    )


class UpgradeServiceBody(TypedDict, total=False):
    """为客户升级为专员或客户群服务的 JSON 业务字段.

    Attributes:
        open_kf_id: 客服账号 ID。协议字段为 open_kfid。
        external_user_id: 外部联系人 ID。协议字段为 external_userid。
        type: 类型。
        member: 成员信息。
        group_chat: 群聊信息。协议字段为 groupchat。
    """

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]
    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]
    type: Required[int]
    member: JSONObject
    group_chat: Annotated[JSONObject, Field(alias="groupchat")]


BatchgetBody = BatchGetBody
BatchgetResponse = BatchGetResponse
