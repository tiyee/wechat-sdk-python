from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class GetBody(TypedDict, total=False):
    """获取会话内容存档内部群信息的 JSON 业务字段。"""

    room_id: Required[Annotated[JSONValue, Field(alias="roomid")]]


class GetResponse(StatusResponse):
    """获取会话内容存档内部群信息的返回字段。"""

    room_name: JSONValue = Field(
        None, alias="roomname", description="roomid对应的群名称"
    )
    creator: JSONValue = Field(None, description="roomid对应的群创建者，userid")
    room_create_time: JSONValue = Field(None, description="roomid对应的群创建时间")
    notice: JSONValue = Field(None, description="roomid对应的群公告")
    members: JSONValue = Field(None, description="roomid对应的群成员列表")
