"""企业微信学校部门的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse


class CreateBody(TypedDict, total=False):
    """创建部门的 JSON 业务字段.

    Attributes:
        name: 名称。
        parent_id: 父级 ID。协议字段为 parentid。
        id: 标识符。
        type: 类型。
        register_year: 注册年份。
        standard_grade: 标准等级。
        order: 顺序。
        department_admins: 部门管理员。
    """

    name: str
    parent_id: Required[Annotated[int, Field(alias="parentid")]]
    id: int
    type: Required[int]
    register_year: int
    standard_grade: int
    order: int
    department_admins: list[JSONObject]


class CreateResponse(StatusResponse):
    """创建部门的返回字段.

    Attributes:
        id: 创建的部门id。
    """

    id: JSONValue = Field(None, description="创建的部门id")


class ListResponse(StatusResponse):
    """获取部门列表的返回字段.

    Attributes:
        departments: 部门列表数据。
    """

    departments: JSONValue = Field(None, description="部门列表数据")


class UpdateBody(TypedDict, total=False):
    """更新部门的 JSON 业务字段.

    Attributes:
        name: 名称。
        parent_id: 父级 ID。协议字段为 parentid。
        id: 标识符。
        register_year: 注册年份。
        standard_grade: 标准等级。
        order: 顺序。
        new_id: 新标识。
        department_admins: 部门管理员。
    """

    name: str
    parent_id: Annotated[int, Field(alias="parentid")]
    id: Required[int]
    register_year: int
    standard_grade: int
    order: int
    new_id: int
    department_admins: list[JSONObject]
