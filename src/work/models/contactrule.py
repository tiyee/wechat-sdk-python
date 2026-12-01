from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class CreateBody(TypedDict, total=False):
    """创建规则的 JSON 业务字段。"""

    rules: Required[list[JSONValue]]


class CreateResponse(StatusResponse):
    """创建规则的返回字段。"""

    rule_ids: JSONValue = Field(
        None, description="创建成功后生成的规则 ID 列表，与请求 `rules` 顺序对应"
    )


class DeleteBody(TypedDict, total=False):
    """删除规则的 JSON 业务字段。"""

    rule_ids: Required[list[JSONValue]]


class ListResponse(StatusResponse):
    """读取规则列表的返回字段。"""

    rules: JSONValue = Field(None, description="通讯录隐藏规则列表")


class UpdateBody(TypedDict, total=False):
    """修改规则的 JSON 业务字段。"""

    rules: Required[list[JSONValue]]


class UpdateResponse(StatusResponse):
    """修改规则的返回字段。"""

    rules: JSONValue = Field(None, description="rules")
