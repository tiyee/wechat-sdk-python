from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class CreateRuleBody(TypedDict, total=False):
    """新增智能表格指定成员额外权限的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    name: Required[str]


class CreateRuleResponse(StatusResponse):
    """新增智能表格指定成员额外权限的返回字段。"""

    rule_id: Optional[int] = Field(None, description="成员权限规则id")


class DeleteRuleBody(TypedDict, total=False):
    """删除智能表格指定成员额外权限的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    rule_id_list: Required[list[JSONValue]]


class GetSheetPrivBody(TypedDict, total=False):
    """查询智能表格子表权限的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    type: Required[int]
    rule_id_list: list[JSONValue]


class GetSheetPrivResponse(StatusResponse):
    """查询智能表格子表权限的返回字段。"""

    rule_list: JSONValue = Field(None, description="权限列表")


class ModRuleMemberBody(TypedDict, total=False):
    """更新智能表格指定成员额外权限的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    rule_id: Required[int]
    add_member_range: JSONObject
    del_member_range: JSONObject


class UpdateSheetPrivBody(TypedDict, total=False):
    """更新智能表格子表权限的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    type: Required[int]
    rule_id: int
    name: str
    priv_list: list[JSONValue]
