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
    group_openid: Optional[str]
    state: Optional[JSONNumber]


class ParameterListFields(RequestFields, total=False):
    name: Optional[str]
    value: Optional[str]


class TemplateInfoFields(RequestFields, total=False):
    parameter_list: Optional[list[ParameterListFields]]


class CreateActivityIdParams(BaseRequest):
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
    activity_id: Optional[str] = Field(None, description="动态消息的 ID")
    expiration_time: Optional[int] = Field(None, description="activity_id 的过期时间戳")


class SetChatToolMsgRequest(BaseRequest):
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
    activity_id: str = Field(
        description="动态消息的 ID，通过 createActivityId 接口获取。"
    )
    target_state: int = Field(description="动态消息修改后的状态。")
    template_info: RequestObject[TemplateInfoFields] = Field(
        description="动态消息对应的模板信息。"
    )
