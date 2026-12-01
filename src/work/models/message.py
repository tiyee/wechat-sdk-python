from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class RecallBody(TypedDict, total=False):
    """撤回应用消息的 JSON 业务字段。"""

    msg_id: Required[Annotated[JSONValue, Field(alias="msgid")]]


class SendResponse(StatusResponse):
    """向指定成员、部门或标签发送应用消息的返回字段。"""

    invalid_user: JSONValue = Field(
        None,
        alias="invaliduser",
        description="不合法的userid，不区分大小写，统一转为小写",
    )
    invalid_party: JSONValue = Field(
        None, alias="invalidparty", description="不合法的partyid"
    )
    invalid_tag: JSONValue = Field(
        None, alias="invalidtag", description="不合法的标签id"
    )
    unlicensed_user: JSONValue = Field(
        None, alias="unlicenseduser", description="没有基础接口许可(包含已过期)的userid"
    )
    msg_id: JSONValue = Field(
        None, alias="msgid", description="消息id，用于撤回应用消息"
    )
    response_code: JSONValue = Field(
        None,
        description="仅消息类型为“按钮交互型”，“投票选择型”和“多项选择型”，以及填写了action_menu字段的文本通知型、图文展示型的模板卡片消息返回，应用可使用response_code调用更新模版卡片消息接口，72小时内有效，且只能使用一次",
    )


class UpdateTemplateCardBody(TypedDict, total=False):
    """更新模版卡片消息的 JSON 业务字段。"""

    user_ids: Annotated[list[JSONValue], Field(alias="userids")]
    party_ids: Annotated[list[JSONValue], Field(alias="partyids")]
    tag_ids: Annotated[list[JSONValue], Field(alias="tagids")]
    at_all: Annotated[JSONValue, Field(alias="atall")]
    agent_id: Required[Annotated[JSONValue, Field(alias="agentid")]]
    response_code: Required[JSONValue]
    button: JSONObject
    template_card: JSONObject
    enable_id_trans: int


class UpdateTemplateCardResponse(StatusResponse):
    """更新模版卡片消息的返回字段。"""

    invalid_user: JSONValue = Field(
        None, alias="invaliduser", description="invaliduser"
    )


class SendBody(TypedDict, total=False):
    """应用消息的顶层请求字段。"""

    to_user: Annotated[str, Field(alias="touser")]
    to_party: Annotated[str, Field(alias="toparty")]
    to_tag: Annotated[str, Field(alias="totag")]
    agent_id: Required[Annotated[int, Field(alias="agentid")]]
    msg_type: Required[Annotated[str, Field(alias="msgtype")]]
    text: JSONObject
    image: JSONObject
    voice: JSONObject
    video: JSONObject
    file: JSONObject
    text_card: Annotated[JSONObject, Field(alias="textcard")]
    news: JSONObject
    mp_news: Annotated[JSONObject, Field(alias="mpnews")]
    markdown: JSONObject
    mini_program_notice: Annotated[JSONObject, Field(alias="miniprogram_notice")]
    interactive_task_card: Annotated[JSONObject, Field(alias="interactive_taskcard")]
    template_card: JSONObject
    safe: int
    enable_id_trans: int
    enable_duplicate_check: int
    duplicate_check_interval: int
