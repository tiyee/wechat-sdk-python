"""企业微信消息的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, JSONValue
from ...core.models import StatusResponse as StatusResponse


class RecallBody(TypedDict, total=False):
    """撤回应用消息的 JSON 业务字段.

    Attributes:
        msg_id: 消息 ID。协议字段为 msgid。
    """

    msg_id: Required[Annotated[str, Field(alias="msgid")]]


class SendResponse(StatusResponse):
    """向指定成员、部门或标签发送应用消息的返回字段.

    Attributes:
        invalid_user: 不合法的userid，不区分大小写，统一转为小写。协议字段为 invaliduser。
        invalid_party: 不合法的partyid。协议字段为 invalidparty。
        invalid_tag: 不合法的标签id。协议字段为 invalidtag。
        unlicensed_user: 没有基础接口许可(包含已过期)的userid。协议字段为 unlicenseduser。
        msg_id: 消息id，用于撤回应用消息。协议字段为 msgid。
        response_code: 仅消息类型为“按钮交互型”，“投票选择型”和“多项选择型”，以及填写了action_menu字段的文本通知型、图文展示型的模板卡片消息返回，应用可使用response_code调用更新模版卡片消息接口，72小时内有效，且只能使用一次。
    """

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
    """更新模版卡片消息的 JSON 业务字段.

    Attributes:
        user_ids: 用户 ID 集合。协议字段为 userids。
        party_ids: 部门 ID 列表。协议字段为 partyids。
        tag_ids: 标签 ID 列表。协议字段为 tagids。
        at_all: 是否提醒所有人。协议字段为 atall。
        agent_id: 企业应用 ID。协议字段为 agentid。
        response_code: 响应码。
        button: 菜单按钮。
        template_card: 模板卡片。
        enable_id_trans: 是否启用 ID 转换。
    """

    user_ids: Annotated[list[str], Field(alias="userids")]
    party_ids: Annotated[list[int], Field(alias="partyids")]
    tag_ids: Annotated[list[int], Field(alias="tagids")]
    at_all: Annotated[int, Field(alias="atall")]
    agent_id: Required[Annotated[int, Field(alias="agentid")]]
    response_code: Required[str]
    button: JSONObject
    template_card: JSONObject
    enable_id_trans: int


class UpdateTemplateCardResponse(StatusResponse):
    """更新模版卡片消息的返回字段.

    Attributes:
        invalid_user: 无效用户。协议字段为 invaliduser。
    """

    invalid_user: JSONValue = Field(
        None, alias="invaliduser", description="invaliduser"
    )


class SendBody(TypedDict, total=False):
    """应用消息的顶层请求字段.

    Attributes:
        to_user: 接收用户。协议字段为 touser。
        to_party: 目标部门。协议字段为 toparty。
        to_tag: 目标标签。协议字段为 totag。
        agent_id: 企业应用 ID。协议字段为 agentid。
        msg_type: 消息类型。协议字段为 msgtype。
        text: 文本内容。
        image: 图片。
        voice: 语音内容。
        video: 视频内容。
        file: 文件内容。
        text_card: 文本卡片。协议字段为 textcard。
        news: 图文消息。
        mp_news: 图文消息。协议字段为 mpnews。
        markdown: Markdown 正文。
        mini_program_notice: 小程序通知。协议字段为 miniprogram_notice。
        interactive_task_card: 交互式任务卡片。协议字段为 interactive_taskcard。
        template_card: 模板卡片。
        safe: 保密设置。
        enable_id_trans: 是否启用 ID 转换。
        enable_duplicate_check: 是否检查重复提交。
        duplicate_check_interval: 重复检查间隔。
    """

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
