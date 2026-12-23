"""小程序消息管理动态消息的数据模型."""

from typing import List, Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class ParticipatorInfoListFields(RequestFields, total=False):
    """更新后的聊天室成员状态条目.

    Attributes:
        group_openid: 群 OpenID。
        state: 用户对卡片事件的完成状态。
    """

    group_openid: Optional[str]
    state: Optional[JSONNumber]


class ParameterListFields(RequestFields, total=False):
    """消息模板参数.

    Attributes:
        name: 名称。
        value: 字段值。
    """

    name: Optional[str]
    value: Optional[str]


class TemplateInfoFields(RequestFields, total=False):
    """动态消息对应的模板信息.

    Attributes:
        parameter_list: 模板中需要修改的参数。
    """

    parameter_list: Optional[list[ParameterListFields]]


class CreateActivityIdParams(BaseRequest):
    """创建activity_id的查询参数.

    Attributes:
        union_id: 为私密消息创建activity_id时，指定分享者为unionid用户。
        open_id: 为私密消息创建activity_id时，指定分享者为openid用户。
    """

    union_id: Optional[str] = Field(
        None,
        alias="unionid",
        description="为私密消息创建activity_id时，指定分享者为unionid用户",
    )
    open_id: Optional[str] = Field(
        None,
        alias="openid",
        description="为私密消息创建activity_id时，指定分享者为openid用户",
    )


class CreateActivityIdResponse(BaseResponse):
    """创建activity_id的响应数据.

    Attributes:
        activity_id: 动态消息的 ID。
        expiration_time: activity_id 的过期时间戳。
    """

    activity_id: Optional[str] = Field(None, description="动态消息的 ID")
    expiration_time: Optional[int] = Field(None, description="activity_id 的过期时间戳")


class SetChatToolMsgRequest(BaseRequest):
    """修改小程序聊天工具的动态卡片消息的请求参数.

    Attributes:
        activity_id: 动态消息的 ID，通过 createActivityId 接口获取。
        target_state: 动态消息修改后的状态。
        template_id: 模板id。
        participator_info_list: 更新后的聊天室成员状态。
        version_type: 0 正式版。
    """

    activity_id: str = Field(
        description="动态消息的 ID，通过 createActivityId 接口获取。"
    )
    target_state: int = Field(description="动态消息修改后的状态。")
    template_id: str = Field(description="模板id。")
    participator_info_list: Optional[
        List[RequestObject[ParticipatorInfoListFields]]
    ] = Field(None, description="更新后的聊天室成员状态。")
    version_type: int = Field(description="0 正式版。")


class SetUpdatableMsgRequest(BaseRequest):
    """修改动态消息的请求参数.

    Attributes:
        activity_id: 动态消息的 ID，通过 createActivityId 接口获取。
        target_state: 动态消息修改后的状态。
        template_info: 动态消息对应的模板信息。
    """

    activity_id: str = Field(
        description="动态消息的 ID，通过 createActivityId 接口获取。"
    )
    target_state: int = Field(description="动态消息修改后的状态。")
    template_info: RequestObject[TemplateInfoFields] = Field(
        description="动态消息对应的模板信息。"
    )
