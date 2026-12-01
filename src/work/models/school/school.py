from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetChatCreateModeResponse(StatusResponse):
    """获取创建方式的返回字段。"""

    create_mode: JSONValue = Field(
        None,
        description="创建模式取值范围：&#160;&#160;&#160;&#160;0 - 自动创建&#160;&#160;&#160;&#160;1 - 手动创建",
    )


class GetPaymentResultBody(TypedDict, total=False):
    """获取学生付款结果的 JSON 业务字段。"""

    payment_id: Required[JSONValue]


class GetPaymentResultResponse(StatusResponse):
    """获取学生付款结果的返回字段。"""

    project_name: JSONValue = Field(None, description="project_name")
    amount: JSONValue = Field(None, description="amount")
    payment_result: JSONValue = Field(
        None, description="学生付款信息列表，详情见PayInfo说明"
    )


class GetTeacherViewModeResponse(StatusResponse):
    """获取「老师可查看班级」的模式的返回字段。"""

    view_mode: JSONValue = Field(
        None, description="查看模式, 1-全部班级, 2-仅负责范围内的班级"
    )


class GetTradeBody(TypedDict, total=False):
    """获取订单详情的 JSON 业务字段。"""

    payment_id: Required[JSONValue]
    trade_no: Required[JSONValue]


class GetTradeResponse(StatusResponse):
    """获取订单详情的返回字段。"""

    transaction_id: JSONValue = Field(None, description="微信交易单号")
    pay_time: JSONValue = Field(None, description="交易时间")


class GetUserInfoResponse(StatusResponse):
    """获取家校访问用户身份的返回字段。"""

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
    """设置家校通讯录自动同步模式的 JSON 业务字段。"""

    arch_sync_mode: Required[JSONValue]


class SetChatCreateModeBody(TypedDict, total=False):
    """设置创建方式的 JSON 业务字段。"""

    create_mode: Required[JSONValue]


class SetParentVisibleAgentBody(TypedDict, total=False):
    """设置家长可使用的应用的 JSON 业务字段。"""

    agent_ids: Required[Annotated[list[JSONValue], Field(alias="agentids")]]
    parent_visible: Required[JSONValue]


class SetParentVisibleAgentResponse(StatusResponse):
    """设置家长可使用的应用的返回字段。"""

    invalid_agent_ids: JSONValue = Field(
        None,
        alias="invalid_agentids",
        description="不合法的agentid列表，包含不存在的agentid、不符合设置规则的agentid以及无权限设置的agentid",
    )


class SetTeacherViewModeBody(TypedDict, total=False):
    """设置「老师可查看班级」的模式的 JSON 业务字段。"""

    view_mode: Required[JSONValue]


class SetUpgradeInfoBody(TypedDict, total=False):
    """修改自动升年级的配置的 JSON 业务字段。"""

    upgrade_time: JSONValue
    upgrade_switch: JSONValue


class SetUpgradeInfoResponse(StatusResponse):
    """修改自动升年级的配置的返回字段。"""

    next_upgrade_time: JSONValue = Field(
        None,
        description="下次升级的时间，只有年月日有效，如果该学校今年已经升过年级，那本参数会给明年对应日期的时间戳",
    )


GetuserinfoResponse = GetUserInfoResponse
