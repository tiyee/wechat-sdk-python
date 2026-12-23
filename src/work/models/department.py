"""企业微信部门的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import TypedDict

from ...core.models import JSONValue
from ...core.models import StatusResponse as StatusResponse


class CreateBody(TypedDict, total=False):
    """创建部门的 JSON 业务字段.

    Attributes:
        name_en: 英文名称。
        order: 顺序。
        id: 标识符。
    """

    name_en: Optional[str]
    order: Optional[int]
    id: Optional[int]


class CreateResponse(StatusResponse):
    """创建部门的返回字段.

    Attributes:
        id: 创建的部门id。
    """

    id: JSONValue = Field(None, description="创建的部门id")


class GetResponse(StatusResponse):
    """获取单个部门详情的返回字段.

    Attributes:
        department: 部门详情。
    """

    department: JSONValue = Field(None, description="部门详情")


class ListResponse(StatusResponse):
    """获取部门列表的返回字段.

    Attributes:
        department: 部门列表数据。
    """

    department: JSONValue = Field(None, description="部门列表数据")


class SimpleListResponse(StatusResponse):
    """获取子部门ID列表的返回字段.

    Attributes:
        department_id: 部门列表数据。
    """

    department_id: JSONValue = Field(None, description="部门列表数据")


class UpdateBody(TypedDict, total=False):
    """更新部门的 JSON 业务字段.

    Attributes:
        name: 名称。
        name_en: 英文名称。
        parent_id: 父级 ID。协议字段为 parentid。
        order: 顺序。
    """

    name: Optional[str]
    name_en: Optional[str]
    parent_id: Annotated[Optional[int], Field(alias="parentid")]
    order: Optional[int]


SimplelistResponse = SimpleListResponse


class CreateRequestBody(CreateBody):
    """创建部门的请求体.

    Attributes:
        name: 名称，最小长度为 1。
        parent_id: 父级 ID。协议字段为 parentid。
    """

    name: Annotated[str, Field(min_length=1)]
    parent_id: Annotated[int, Field(alias="parentid")]


class UpdateRequestBody(UpdateBody):
    """更新部门的请求体.

    Attributes:
        department_id: 部门 ID。协议字段为 id。
    """

    department_id: Annotated[int, Field(alias="id")]
