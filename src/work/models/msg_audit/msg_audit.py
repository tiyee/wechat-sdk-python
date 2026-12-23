"""企业微信会话内容存档的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue, StatusResponse


class CheckRoomAgreeBody(TypedDict, total=False):
    """查询群聊中外部成员的会话存档同意情况的 JSON 业务字段.

    Attributes:
        room_id: 房间 ID。协议字段为 roomid。
    """

    room_id: Required[Annotated[str, Field(alias="roomid")]]


class CheckRoomAgreeResponse(StatusResponse):
    """查询群聊中外部成员的会话存档同意情况的返回字段.

    Attributes:
        agree_info: 同意情况。协议字段为 agreeinfo。
    """

    agree_info: JSONValue = Field(None, alias="agreeinfo", description="同意情况")


class CheckSingleAgreeBody(TypedDict, total=False):
    """查询单聊中外部成员的会话存档同意情况的 JSON 业务字段.

    Attributes:
        info: 信息。
    """

    info: Required[list[JSONObject]]


class CheckSingleAgreeResponse(StatusResponse):
    """查询单聊中外部成员的会话存档同意情况的返回字段.

    Attributes:
        agree_info: 同意情况。协议字段为 agreeinfo。
    """

    agree_info: JSONValue = Field(None, alias="agreeinfo", description="同意情况")


class GetPermitUserListBody(TypedDict, total=False):
    """获取会话内容存档开启成员列表的 JSON 业务字段.

    Attributes:
        type: 类型。
    """

    type: int


class GetPermitUserListResponse(StatusResponse):
    """获取会话内容存档开启成员列表的返回字段.

    Attributes:
        ids: 设置在开启范围内的成员的userid列表。
    """

    ids: JSONValue = Field(None, description="设置在开启范围内的成员的userid列表")


class GetRobotInfoResponse(StatusResponse):
    """获取会话内容的返回字段.

    Attributes:
        data: 业务数据。
    """

    data: JSONValue = Field(None, description="data")
