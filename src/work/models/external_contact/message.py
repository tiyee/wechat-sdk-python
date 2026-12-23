"""企业微信客户联系消息的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import TypedDict

from ....core.models import JSONObject, JSONValue, StatusResponse


class SendResponse(StatusResponse):
    """发送「学校通知」的返回字段.

    Attributes:
        invalid_parent_user_id: 无效家长用户标识。协议字段为 invalid_parent_userid。
        invalid_student_user_id: 无效学生用户标识。协议字段为 invalid_student_userid。
        invalid_party: 无效部门。
    """

    invalid_parent_user_id: JSONValue = Field(
        None, alias="invalid_parent_userid", description="invalid_parent_userid"
    )
    invalid_student_user_id: JSONValue = Field(
        None, alias="invalid_student_userid", description="invalid_student_userid"
    )
    invalid_party: JSONValue = Field(None, description="invalid_party")


class SendBody(TypedDict, total=False):
    """学校通知的顶层请求字段.

    Attributes:
        recv_scope: 接收范围。
        to_parent_user_id: 目标家长用户 ID。协议字段为 to_parent_userid。
        to_student_user_id: 目标学生用户 ID。协议字段为 to_student_userid。
        to_party: 目标部门。
        to_all: 是否发送给所有人。协议字段为 toall。
        agent_id: 企业应用 ID。协议字段为 agentid。
        msg_type: 消息类型。协议字段为 msgtype。
        text: 文本内容。
        image: 图片。
        voice: 语音内容。
        video: 视频内容。
        file: 文件内容。
        news: 图文消息。
        mp_news: 图文消息。协议字段为 mpnews。
        mini_program: 小程序信息。协议字段为 miniprogram。
        enable_id_trans: 是否启用 ID 转换。
        enable_duplicate_check: 是否检查重复提交。
        duplicate_check_interval: 重复检查间隔。
    """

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
