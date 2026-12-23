"""企业微信学校的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONValue
from ....core.models import StatusResponse as StatusResponse


class GetChatCreateModeResponse(StatusResponse):
    """获取创建方式的返回字段.

    Attributes:
        create_mode: 创建模式取值范围：&#160;&#160;&#160;&#160;0 - 自动创建&#160;&#160;&#160;&#160;1 - 手动创建。
    """

    create_mode: JSONValue = Field(
        None,
        description="创建模式取值范围：&#160;&#160;&#160;&#160;0 - 自动创建&#160;&#160;&#160;&#160;1 - 手动创建",
    )


class GetPaymentResultBody(TypedDict, total=False):
    """获取学生付款结果的 JSON 业务字段.

    Attributes:
        payment_id: 支付 ID。
    """

    payment_id: Required[str]


class GetPaymentResultResponse(StatusResponse):
    """获取学生付款结果的返回字段.

    Attributes:
        project_name: 项目名称。
        amount: 金额。
        payment_result: 学生付款信息列表，详情见PayInfo说明。
    """

    project_name: JSONValue = Field(None, description="project_name")
    amount: JSONValue = Field(None, description="amount")
    payment_result: JSONValue = Field(
        None, description="学生付款信息列表，详情见PayInfo说明"
    )


class GetTeacherViewModeResponse(StatusResponse):
    """获取「老师可查看班级」的模式的返回字段.

    Attributes:
        view_mode: 查看模式, 1-全部班级, 2-仅负责范围内的班级。
    """

    view_mode: JSONValue = Field(
        None, description="查看模式, 1-全部班级, 2-仅负责范围内的班级"
    )


class GetTradeBody(TypedDict, total=False):
    """获取订单详情的 JSON 业务字段.

    Attributes:
        payment_id: 支付 ID。
        trade_no: 交易号。
    """

    payment_id: Required[str]
    trade_no: Required[str]


class GetTradeResponse(StatusResponse):
    """获取订单详情的返回字段.

    Attributes:
        transaction_id: 微信交易单号。
        pay_time: 交易时间。
    """

    transaction_id: JSONValue = Field(None, description="微信交易单号")
    pay_time: JSONValue = Field(None, description="交易时间")


class GetUserInfoResponse(StatusResponse):
    """获取家校访问用户身份的返回字段.

    Attributes:
        device_id: 手机设备号(由企业微信在安装时随机生成，删除重装会改变，升级不受影响)。协议字段为 DeviceId。
        parent_user_id: 家校通讯录里家长的userid。协议字段为 parent_userid。
        student_user_id: 家校通讯录里的学生账号。协议字段为 student_userid。
    """

    device_id: JSONValue = Field(
        None,
        alias="DeviceId",
        description="手机设备号(由企业微信在安装时随机生成，删除重装会改变，升级不受影响)",
    )
    parent_user_id: JSONValue = Field(
        None, alias="parent_userid", description="家校通讯录里家长的userid"
    )
    student_user_id: Optional[str] = Field(
        None, alias="student_userid", description="家校通讯录里的学生账号"
    )


class SetArchSyncModeBody(TypedDict, total=False):
    """设置家校通讯录自动同步模式的 JSON 业务字段.

    Attributes:
        arch_sync_mode: 组织架构同步方式。
    """

    arch_sync_mode: Required[int]


class SetChatCreateModeBody(TypedDict, total=False):
    """设置创建方式的 JSON 业务字段.

    Attributes:
        create_mode: 创建方式。
    """

    create_mode: Required[int]


class SetParentVisibleAgentBody(TypedDict, total=False):
    """设置家长可使用的应用的 JSON 业务字段.

    Attributes:
        agent_ids: 企业应用 ID 列表。协议字段为 agentids。
        parent_visible: 家长是否可见。
    """

    agent_ids: Required[Annotated[list[int], Field(alias="agentids")]]
    parent_visible: Required[bool]


class SetParentVisibleAgentResponse(StatusResponse):
    """设置家长可使用的应用的返回字段.

    Attributes:
        invalid_agent_ids: 不合法的agentid列表，包含不存在的agentid、不符合设置规则的agentid以及无权限设置的agentid。协议字段为 invalid_agentids。
    """

    invalid_agent_ids: JSONValue = Field(
        None,
        alias="invalid_agentids",
        description="不合法的agentid列表，包含不存在的agentid、不符合设置规则的agentid以及无权限设置的agentid",
    )


class SetTeacherViewModeBody(TypedDict, total=False):
    """设置「老师可查看班级」的模式的 JSON 业务字段.

    Attributes:
        view_mode: 视图模式。
    """

    view_mode: Required[int]


class SetUpgradeInfoBody(TypedDict, total=False):
    """修改自动升年级的配置的 JSON 业务字段.

    Attributes:
        upgrade_time: 升级时间。
        upgrade_switch: 升级开关。
    """

    upgrade_time: int
    upgrade_switch: int


class SetUpgradeInfoResponse(StatusResponse):
    """修改自动升年级的配置的返回字段.

    Attributes:
        next_upgrade_time: 下次升级的时间，只有年月日有效，如果该学校今年已经升过年级，那本参数会给明年对应日期的时间戳。
    """

    next_upgrade_time: JSONValue = Field(
        None,
        description="下次升级的时间，只有年月日有效，如果该学校今年已经升过年级，那本参数会给明年对应日期的时间戳",
    )


GetuserinfoResponse = GetUserInfoResponse
