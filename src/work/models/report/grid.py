from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class AddBody(TypedDict, total=False):
    """添加网格的 JSON 业务字段。"""

    grid_name: Required[JSONValue]
    grid_parent_id: Required[JSONValue]
    grid_admin: Required[list[JSONValue]]
    grid_member: list[JSONValue]


class AddCataBody(TypedDict, total=False):
    """添加事件类别的 JSON 业务字段。"""

    category_name: Required[JSONValue]
    level: Required[JSONValue]
    parent_category_id: JSONValue


class AddCataResponse(StatusResponse):
    """添加事件类别的返回字段。"""

    category_id: JSONValue = Field(None, description="分类id")


class AddResponse(StatusResponse):
    """添加网格的返回字段。"""

    grid_id: JSONValue = Field(None, description="网格id")
    invalid_user_ids: JSONValue = Field(
        None, alias="invalid_userids", description="不合法的userid"
    )


class DeleteBody(TypedDict, total=False):
    """删除网格的 JSON 业务字段。"""

    grid_id: Required[JSONValue]


class DeleteCataBody(TypedDict, total=False):
    """删除事件类别的 JSON 业务字段。"""

    category_id: Required[JSONValue]


class GetUserGridInfoBody(TypedDict, total=False):
    """获取用户负责及参与的网格列表的 JSON 业务字段。"""

    user_id: Required[Annotated[JSONValue, Field(alias="userid")]]


class GetUserGridInfoResponse(StatusResponse):
    """获取用户负责及参与的网格列表的返回字段。"""

    manage_grids: JSONValue = Field(None, description="作为管理员管理的网格信息")
    joined_grids: JSONValue = Field(None, description="作为成员参与的grid信息")


class ListBody(TypedDict, total=False):
    """获取网格列表的 JSON 业务字段。"""

    grid_id: JSONValue


class ListCataResponse(StatusResponse):
    """获取事件类别列表的返回字段。"""

    category_list: JSONValue = Field(None, description="category_list")


class ListResponse(StatusResponse):
    """获取网格列表的返回字段。"""

    grid_list: JSONValue = Field(None, description="grid_list")


class UpdateBody(TypedDict, total=False):
    """编辑网格的 JSON 业务字段。"""

    grid_id: Required[JSONValue]
    grid_name: Required[JSONValue]
    grid_parent_id: Required[JSONValue]
    grid_admin: Required[list[JSONValue]]
    grid_member: list[JSONValue]


class UpdateCataBody(TypedDict, total=False):
    """修改事件类别的 JSON 业务字段。"""

    category_id: Required[JSONValue]
    category_name: Required[JSONValue]
    level: Required[JSONValue]
    parent_category_id: JSONValue


class UpdateResponse(StatusResponse):
    """编辑网格的返回字段。"""

    invalid_user_ids: JSONValue = Field(
        None, alias="invalid_userids", description="不合法的userid"
    )
