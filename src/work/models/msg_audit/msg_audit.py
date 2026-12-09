from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue, StatusResponse


class CheckRoomAgreeBody(TypedDict, total=False):
    """查询群聊中外部成员的会话存档同意情况的 JSON 业务字段。"""

    room_id: Required[Annotated[str, Field(alias="roomid")]]


class CheckRoomAgreeResponse(StatusResponse):
    """查询群聊中外部成员的会话存档同意情况的返回字段。"""

    agree_info: JSONValue = Field(None, alias="agreeinfo", description="同意情况")


class CheckSingleAgreeBody(TypedDict, total=False):
    """查询单聊中外部成员的会话存档同意情况的 JSON 业务字段。"""

    info: Required[list[JSONObject]]


class CheckSingleAgreeResponse(StatusResponse):
    """查询单聊中外部成员的会话存档同意情况的返回字段。"""

    agree_info: JSONValue = Field(None, alias="agreeinfo", description="同意情况")


class GetPermitUserListBody(TypedDict, total=False):
    """获取会话内容存档开启成员列表的 JSON 业务字段。"""

    type: int


class GetPermitUserListResponse(StatusResponse):
    """获取会话内容存档开启成员列表的返回字段。"""

    ids: JSONValue = Field(None, description="设置在开启范围内的成员的userid列表")


class GetRobotInfoResponse(StatusResponse):
    """获取会话内容的返回字段。"""

    data: JSONValue = Field(None, description="data")
