from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class RecallBody(TypedDict, total=False):
    """撤回应用消息的 JSON 业务字段。"""

    msgid: Required[JSONValue]


class SendResponse(StatusResponse):
    """向指定成员、部门或标签发送应用消息的返回字段。"""

    invaliduser: JSONValue = Field(
        None, description="不合法的userid，不区分大小写，统一转为小写"
    )
    invalidparty: JSONValue = Field(None, description="不合法的partyid")
    invalidtag: JSONValue = Field(None, description="不合法的标签id")
    unlicenseduser: JSONValue = Field(
        None, description="没有基础接口许可(包含已过期)的userid"
    )
    msgid: JSONValue = Field(None, description="消息id，用于撤回应用消息")
    response_code: JSONValue = Field(
        None,
        description="仅消息类型为“按钮交互型”，“投票选择型”和“多项选择型”，以及填写了action_menu字段的文本通知型、图文展示型的模板卡片消息返回，应用可使用response_code调用更新模版卡片消息接口，72小时内有效，且只能使用一次",
    )


class UpdateTemplateCardBody(TypedDict, total=False):
    """更新模版卡片消息的 JSON 业务字段。"""

    userids: list[JSONValue]
    partyids: list[JSONValue]
    tagids: list[JSONValue]
    atall: JSONValue
    agentid: Required[JSONValue]
    response_code: Required[JSONValue]
    button: JSONObject
    template_card: JSONObject
    enable_id_trans: int


class UpdateTemplateCardResponse(StatusResponse):
    """更新模版卡片消息的返回字段。"""

    invaliduser: JSONValue = Field(None, description="invaliduser")
