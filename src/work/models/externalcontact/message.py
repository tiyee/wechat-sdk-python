from typing import Annotated

from pydantic import Field
from typing_extensions import TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue, StatusResponse


class SendResponse(StatusResponse):
    """发送「学校通知」的返回字段。"""

    invalid_parent_user_id: JSONValue = Field(
        None, alias="invalid_parent_userid", description="invalid_parent_userid"
    )
    invalid_student_user_id: JSONValue = Field(
        None, alias="invalid_student_userid", description="invalid_student_userid"
    )
    invalid_party: JSONValue = Field(None, description="invalid_party")


class SendBody(TypedDict, total=False):
    """学校通知的顶层请求字段。"""

    recv_scope: int
    to_parent_user_id: Annotated[list[str], Field(alias="to_parent_userid")]
    to_student_user_id: Annotated[list[str], Field(alias="to_student_userid")]
    to_party: list[int]
    to_all: Annotated[int, Field(alias="toall")]
    agent_id: Annotated[int, Field(alias="agentid")]
    msg_type: Annotated[str, Field(alias="msgtype")]
    text: JSONObject
    image: JSONObject
    voice: JSONObject
    video: JSONObject
    file: JSONObject
    news: JSONObject
    mp_news: Annotated[JSONObject, Field(alias="mpnews")]
    mini_program: Annotated[JSONObject, Field(alias="miniprogram")]
    enable_id_trans: int
    enable_duplicate_check: int
    duplicate_check_interval: int
