from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class CreateBody(TypedDict, total=False):
    """创建部门的 JSON 业务字段。"""

    name: JSONValue
    parent_id: Required[Annotated[JSONValue, Field(alias="parentid")]]
    id: JSONValue
    type: Required[JSONValue]
    register_year: JSONValue
    standard_grade: JSONValue
    order: JSONValue
    department_admins: list[JSONValue]


class CreateResponse(StatusResponse):
    """创建部门的返回字段。"""

    id: JSONValue = Field(None, description="创建的部门id")


class ListResponse(StatusResponse):
    """获取部门列表的返回字段。"""

    departments: JSONValue = Field(None, description="部门列表数据")


class UpdateBody(TypedDict, total=False):
    """更新部门的 JSON 业务字段。"""

    name: JSONValue
    parent_id: Annotated[JSONValue, Field(alias="parentid")]
    id: Required[JSONValue]
    register_year: JSONValue
    standard_grade: JSONValue
    order: JSONValue
    new_id: JSONValue
    department_admins: list[JSONValue]
