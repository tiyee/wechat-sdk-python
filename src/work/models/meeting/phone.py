from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue, StatusResponse


class CallOutBody(TypedDict, total=False):
    """批量外呼的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    phone_numbers: Required[list[JSONValue]]


class CallOutResponse(StatusResponse):
    """批量外呼的返回字段。"""

    phone_numbers: Optional[list[JSONObject]] = Field(
        None, description="成功外呼的电话号码对象数组"
    )
    invalid_phone_numbers: Optional[list[JSONObject]] = Field(
        None, description="不合法的外呼电话号码对象数组"
    )


class GetCallOutStatusBody(TypedDict, total=False):
    """获取会议的外呼状态的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    cursor: str
    limit: int


class GetCallOutStatusResponse(StatusResponse):
    """获取会议的外呼状态的返回字段。"""

    phone_numbers: Optional[list[JSONObject]] = Field(
        None, description="电话号码对象数组"
    )
    next_cursor: Optional[str] = Field(
        None, description="分页用，下一次拉取列表将该字段填入cursor字段"
    )
    has_more: Optional[bool] = Field(None, description="是否还有待拉取的列表")


class GetTmpOpenIdBody(TypedDict, total=False):
    """获取电话入会的成员ID的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    phone_numbers: Required[list[JSONObject]]


class GetTmpOpenIdResponse(StatusResponse):
    """获取电话入会的成员ID的返回字段。"""

    tmp_open_id_list: Optional[list[JSONObject]] = Field(
        None, alias="tmp_openid_list", description="返回的 tmp_openid 对象数组"
    )


CalloutBody = CallOutBody
CalloutResponse = CallOutResponse
GetCalloutStatusBody = GetCallOutStatusBody
GetCalloutStatusResponse = GetCallOutStatusResponse
GetTmpOpenidBody = GetTmpOpenIdBody
GetTmpOpenidResponse = GetTmpOpenIdResponse
