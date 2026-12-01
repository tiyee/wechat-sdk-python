from typing import Annotated

from pydantic import Field
from typing_extensions import TypedDict

from wechat_sdk.core.models import JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class CreateBody(TypedDict, total=False):
    """创建部门的 JSON 业务字段。"""

    name_en: JSONValue
    order: JSONValue
    id: JSONValue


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

    name: JSONValue
    name_en: JSONValue
    parent_id: Annotated[JSONValue, Field(alias="parentid")]
    order: JSONValue


SimplelistResponse = SimpleListResponse
