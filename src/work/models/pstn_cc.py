from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class CallBody(TypedDict, total=False):
    """发起语音电话的 JSON 业务字段。"""

    callee_user_id: Required[Annotated[list[JSONValue], Field(alias="callee_userid")]]


class CallResponse(StatusResponse):
    """发起语音电话的返回字段。"""

    states: JSONValue = Field(None, description="自动语音来电呼叫状态列表")


class GetStatesBody(TypedDict, total=False):
    """获取接听状态的 JSON 业务字段。"""

    callee_user_id: Required[Annotated[JSONValue, Field(alias="callee_userid")]]
    call_id: Required[Annotated[JSONValue, Field(alias="callid")]]


class GetStatesResponse(StatusResponse):
    """获取接听状态的返回字段。"""

    is_talked: JSONValue = Field(
        None, alias="istalked", description="0.表示未接听，1.表示接听"
    )
    call_time: JSONValue = Field(None, alias="calltime", description="呼叫发起时间戳")
    talk_time: JSONValue = Field(
        None, alias="talktime", description="通话时长单位（s）"
    )
    reason: JSONValue = Field(None, description="呼叫结果状态：0正常结束")


GetstatesBody = GetStatesBody
GetstatesResponse = GetStatesResponse
