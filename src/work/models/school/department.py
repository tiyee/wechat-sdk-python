from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse


class CreateBody(TypedDict, total=False):
    """创建部门的 JSON 业务字段。"""

    name: str
    parent_id: Required[Annotated[int, Field(alias="parentid")]]
    id: int
    type: Required[int]
    register_year: int
    standard_grade: int
    order: int
    department_admins: list[JSONObject]


class CreateResponse(StatusResponse):
    """创建部门的返回字段。"""

    id: JSONValue = Field(None, description="创建的部门id")


class ListResponse(StatusResponse):
    """获取部门列表的返回字段。"""

    departments: JSONValue = Field(None, description="部门列表数据")


class UpdateBody(TypedDict, total=False):
    """更新部门的 JSON 业务字段。"""

    name: str
    parent_id: Annotated[int, Field(alias="parentid")]
    id: Required[int]
    register_year: int
    standard_grade: int
    order: int
    new_id: int
    department_admins: list[JSONObject]
