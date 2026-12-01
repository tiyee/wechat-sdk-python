from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class GetBody(TypedDict, total=False):
    """获取会话状态的 JSON 业务字段。"""

    open_kf_id: Required[Annotated[JSONValue, Field(alias="open_kfid")]]
    external_user_id: Required[Annotated[JSONValue, Field(alias="external_userid")]]


class GetResponse(StatusResponse):
    """获取会话状态的返回字段。"""

    service_state: Optional[int] = Field(
        None, description="当前的会话状态，状态定义参考概述中的表格"
    )
    servicer_user_id: Optional[str] = Field(
        None, alias="servicer_userid", description="接待人员的userid"
    )


class TransBody(TypedDict, total=False):
    """变更会话状态的 JSON 业务字段。"""

    open_kf_id: Required[Annotated[JSONValue, Field(alias="open_kfid")]]
    external_user_id: Required[Annotated[JSONValue, Field(alias="external_userid")]]
    service_state: Required[JSONValue]
    servicer_user_id: Annotated[JSONValue, Field(alias="servicer_userid")]


class TransResponse(StatusResponse):
    """变更会话状态的返回字段。"""

    msg_code: Optional[str] = Field(
        None,
        description="用于发送响应事件消息的code，将会话初次变更为service_state为2和3时，返回回复语code，service_state为4时，返回结束语code",
    )
