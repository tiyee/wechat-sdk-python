from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class AddAccessControlRuleBody(TypedDict, total=False):
    """写入门禁通行规则的 JSON 业务字段。"""

    device_sn_list: Required[list[JSONValue]]
    rule_name: Required[str]
    pass_rule: JSONObject
    remote_pass_rule: JSONObject


class AddAccessControlRuleResponse(StatusResponse):
    """写入门禁通行规则的返回字段。"""

    rule_id: JSONValue = Field(
        None, description="写入门禁规则成功后返回本条规则的rule_id"
    )
    invalid_list: JSONValue = Field(
        None, description="非法的open_userid列表，errcode不为0时此字段有效"
    )


class DelAccessControlRuleBody(TypedDict, total=False):
    """删除门禁通行规则的 JSON 业务字段。"""

    rule_id: Required[str]


class GetAccessControlDataBody(TypedDict, total=False):
    """获取门禁通行原始数据的 JSON 业务字段。"""

    user_type: Required[int]
    begin_time: Required[int]
    end_time: Required[int]
    data_filter_type: Required[int]
    device_sn_list: list[JSONValue]
    open_user_id_list: Annotated[list[JSONValue], Field(alias="open_userid_list")]
    cursor: str
    limit: JSONValue
    agent_id: Annotated[int, Field(alias="agentid")]


class GetAccessControlDataResponse(StatusResponse):
    """获取门禁通行原始数据的返回字段。"""

    access_control_data: JSONValue = Field(
        None, alias="accesscontrol_data", description="门禁通行数据"
    )
    next_cursor: JSONValue = Field(
        None,
        description="分页游标，用于实现分页拉取，拉取下一页数据时需将前一页next_cursor填入请求cursor",
    )


class GetAccessControlRuleBody(TypedDict, total=False):
    """读取门禁通行规则的 JSON 业务字段。"""

    device_sn: Required[str]


class GetAccessControlRuleResponse(StatusResponse):
    """读取门禁通行规则的返回字段。"""

    pass_rule: JSONValue = Field(None, description="门禁规则列表")
    remote_pass_rule: JSONValue = Field(
        None, description="远程开门规则列表，object内各字段含义与 pass_rule_list相同"
    )


class GetAuthInfoBody(TypedDict, total=False):
    """获取硬件授权结果的 JSON 业务字段。"""

    agent_id: Annotated[int, Field(alias="agentid")]


class GetAuthInfoResponse(StatusResponse):
    """获取硬件授权结果的返回字段。"""

    device_list: JSONValue = Field(None, description="授权读取数据的设备列表")


class GetCheckInDataBody(TypedDict, total=False):
    """获取考勤打卡原始数据的 JSON 业务字段。"""

    user_type: Required[int]
    begin_time: Required[int]
    end_time: Required[int]
    data_filter_type: Required[int]
    device_sn_list: list[JSONValue]
    cursor: str
    limit: JSONValue
    agent_id: Annotated[int, Field(alias="agentid")]


class GetCheckInDataResponse(StatusResponse):
    """获取考勤打卡原始数据的返回字段。"""

    check_in_data: JSONValue = Field(None, alias="checkindata", description="打卡数据")
    next_cursor: JSONValue = Field(
        None,
        description="分页游标，用于实现分页拉取，拉取下一页数据时需将前一页next_cursor填入请求cursor",
    )


class GetTemperatureDataBody(TypedDict, total=False):
    """获取温度检测原始数据的 JSON 业务字段。"""

    user_type: Required[int]
    begin_time: Required[int]
    end_time: Required[int]
    data_filter_type: Required[int]
    device_sn_list: list[JSONValue]
    open_user_id_list: Annotated[list[JSONValue], Field(alias="open_userid_list")]
    cursor: str
    limit: JSONValue
    agent_id: Annotated[int, Field(alias="agentid")]


class GetTemperatureDataResponse(StatusResponse):
    """获取温度检测原始数据的返回字段。"""

    temperature_data: JSONValue = Field(None, description="测温检测数据")
    next_cursor: JSONValue = Field(
        None,
        description="分页游标，用于实现分页拉取，拉取下一页数据时需将前一页next_cursor填入请求cursor",
    )


class ModAccessControlRuleBody(TypedDict, total=False):
    """修改门禁通行规则的 JSON 业务字段。"""

    rule_id: Required[str]
    device_sn_list: Required[list[JSONValue]]
    rule_name: Required[str]
    pass_rule: JSONObject
    remote_pass_rule: JSONObject


class ModAccessControlRuleResponse(StatusResponse):
    """修改门禁通行规则的返回字段。"""

    invalid_list: JSONValue = Field(
        None, description="非法的open_userid列表，errcode不为0时此字段有效"
    )


AddAccesscontrolRuleBody = AddAccessControlRuleBody
AddAccesscontrolRuleResponse = AddAccessControlRuleResponse
DelAccesscontrolRuleBody = DelAccessControlRuleBody
GetAccesscontrolDataBody = GetAccessControlDataBody
GetAccesscontrolDataResponse = GetAccessControlDataResponse
GetAccesscontrolRuleBody = GetAccessControlRuleBody
GetAccesscontrolRuleResponse = GetAccessControlRuleResponse
GetCheckinDataBody = GetCheckInDataBody
GetCheckinDataResponse = GetCheckInDataResponse
ModAccesscontrolRuleBody = ModAccessControlRuleBody
ModAccesscontrolRuleResponse = ModAccessControlRuleResponse
