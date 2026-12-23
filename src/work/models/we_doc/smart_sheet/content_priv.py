"""企业微信智能表格内容权限的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from .....core.models import JSONObject, JSONValue
from .....core.models import StatusResponse as StatusResponse


class CreateRuleBody(TypedDict, total=False):
    """新增智能表格指定成员额外权限的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        name: 名称。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    name: Required[str]


class CreateRuleResponse(StatusResponse):
    """新增智能表格指定成员额外权限的返回字段.

    Attributes:
        rule_id: 成员权限规则id。
    """

    rule_id: Optional[int] = Field(None, description="成员权限规则id")


class DeleteRuleBody(TypedDict, total=False):
    """删除智能表格指定成员额外权限的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        rule_id_list: 规则 ID 列表。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    rule_id_list: Required[list[int]]


class GetSheetPrivBody(TypedDict, total=False):
    """查询智能表格子表权限的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        type: 类型。
        rule_id_list: 规则 ID 列表。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    type: Required[int]
    rule_id_list: list[int]


class GetSheetPrivResponse(StatusResponse):
    """查询智能表格子表权限的返回字段.

    Attributes:
        rule_list: 权限列表。
    """

    rule_list: JSONValue = Field(None, description="权限列表")


class ModRuleMemberBody(TypedDict, total=False):
    """更新智能表格指定成员额外权限的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        rule_id: 规则 ID。
        add_member_range: 允许新增成员的范围。
        del_member_range: 移除成员的范围。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    rule_id: Required[int]
    add_member_range: JSONObject
    del_member_range: JSONObject


class UpdateSheetPrivBody(TypedDict, total=False):
    """更新智能表格子表权限的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        type: 类型。
        rule_id: 规则 ID。
        name: 名称。
        priv_list: 权限列表。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    type: Required[int]
    rule_id: int
    name: str
    priv_list: list[JSONObject]
