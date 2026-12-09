from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import TypedDict

from ...core.models import JSONValue
from ...core.models import StatusResponse as StatusResponse


class CreateBody(TypedDict, total=False):
    """创建部门的 JSON 业务字段。"""

    name_en: Optional[str]
    order: Optional[int]
    id: Optional[int]


class CreateResponse(StatusResponse):
    """创建部门的返回字段。"""

    id: JSONValue = Field(None, description="创建的部门id")


class GetResponse(StatusResponse):
    """获取单个部门详情的返回字段。"""

    department: JSONValue = Field(None, description="部门详情")


class ListResponse(StatusResponse):
    """获取部门列表的返回字段。"""

    department: JSONValue = Field(None, description="部门列表数据")


class SimpleListResponse(StatusResponse):
    """获取子部门ID列表的返回字段。"""

    department_id: JSONValue = Field(None, description="部门列表数据")


class UpdateBody(TypedDict, total=False):
    """更新部门的 JSON 业务字段。"""

    name: Optional[str]
    name_en: Optional[str]
    parent_id: Annotated[Optional[int], Field(alias="parentid")]
    order: Optional[int]


SimplelistResponse = SimpleListResponse


class CreateRequestBody(CreateBody):
    name: Annotated[str, Field(min_length=1)]
    parent_id: Annotated[int, Field(alias="parentid")]


class UpdateRequestBody(UpdateBody):
    department_id: Annotated[int, Field(alias="id")]
