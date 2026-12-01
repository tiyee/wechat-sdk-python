from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class AddRuleBody(TypedDict, total=False):
    """新增对接规则的 JSON 业务字段。"""

    chain_id: Required[JSONValue]
    rule_info: Required[JSONObject]


class AddRuleResponse(StatusResponse):
    """新增对接规则的返回字段。"""

    rule_id: JSONValue = Field(None, description="上下游规则id")


class DeleteRuleBody(TypedDict, total=False):
    """删除对接规则的 JSON 业务字段。"""

    chain_id: Required[JSONValue]
    rule_id: Required[JSONValue]


class GetRuleInfoBody(TypedDict, total=False):
    """获取对接规则详情的 JSON 业务字段。"""

    chain_id: Required[JSONValue]
    rule_id: Required[JSONValue]


class GetRuleInfoResponse(StatusResponse):
    """获取对接规则详情的返回字段。"""

    rule_info: JSONValue = Field(None, description="上下游关系规则的详情")


class ListIdsBody(TypedDict, total=False):
    """获取对接规则id列表的 JSON 业务字段。"""

    chain_id: Required[JSONValue]


class ListIdsResponse(StatusResponse):
    """获取对接规则id列表的返回字段。"""

    rule_ids: JSONValue = Field(None, description="上下游关系规则的id")


class ModifyRuleBody(TypedDict, total=False):
    """更新对接规则的 JSON 业务字段。"""

    chain_id: Required[JSONValue]
    rule_id: Required[JSONValue]
    rule_info: Required[JSONObject]
