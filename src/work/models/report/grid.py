"""企业微信事件上报网格的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONValue
from ....core.models import StatusResponse as StatusResponse


class AddBody(TypedDict, total=False):
    """添加网格的 JSON 业务字段.

    Attributes:
        grid_name: 网格名称。
        grid_parent_id: 父网格 ID。
        grid_admin: 网格管理员。
        grid_member: 网格成员。
    """

    grid_name: Required[str]
    grid_parent_id: Required[str]
    grid_admin: Required[list[str]]
    grid_member: list[str]


class AddCataBody(TypedDict, total=False):
    """添加事件类别的 JSON 业务字段.

    Attributes:
        category_name: 类目名称。
        level: 层级。
        parent_category_id: 父类目 ID。
    """

    category_name: Required[str]
    level: Required[int]
    parent_category_id: str


class AddCataResponse(StatusResponse):
    """添加事件类别的返回字段.

    Attributes:
        category_id: 分类id。
    """

    category_id: JSONValue = Field(None, description="分类id")


class AddResponse(StatusResponse):
    """添加网格的返回字段.

    Attributes:
        grid_id: 网格id。
        invalid_user_ids: 不合法的userid。协议字段为 invalid_userids。
    """

    grid_id: JSONValue = Field(None, description="网格id")
    invalid_user_ids: JSONValue = Field(
        None, alias="invalid_userids", description="不合法的userid"
    )


class DeleteBody(TypedDict, total=False):
    """删除网格的 JSON 业务字段.

    Attributes:
        grid_id: 网格 ID。
    """

    grid_id: Required[str]


class DeleteCataBody(TypedDict, total=False):
    """删除事件类别的 JSON 业务字段.

    Attributes:
        category_id: 类目 ID。
    """

    category_id: Required[str]


class GetUserGridInfoBody(TypedDict, total=False):
    """获取用户负责及参与的网格列表的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]


class GetUserGridInfoResponse(StatusResponse):
    """获取用户负责及参与的网格列表的返回字段.

    Attributes:
        manage_grids: 作为管理员管理的网格信息。
        joined_grids: 作为成员参与的grid信息。
    """

    manage_grids: JSONValue = Field(None, description="作为管理员管理的网格信息")
    joined_grids: JSONValue = Field(None, description="作为成员参与的grid信息")


class ListBody(TypedDict, total=False):
    """获取网格列表的 JSON 业务字段.

    Attributes:
        grid_id: 网格 ID。
    """

    grid_id: str


class ListCataResponse(StatusResponse):
    """获取事件类别列表的返回字段.

    Attributes:
        category_list: 类目列表。
    """

    category_list: JSONValue = Field(None, description="category_list")


class ListResponse(StatusResponse):
    """获取网格列表的返回字段.

    Attributes:
        grid_list: 网格列表。
    """

    grid_list: JSONValue = Field(None, description="grid_list")


class UpdateBody(TypedDict, total=False):
    """编辑网格的 JSON 业务字段.

    Attributes:
        grid_id: 网格 ID。
        grid_name: 网格名称。
        grid_parent_id: 父网格 ID。
        grid_admin: 网格管理员。
        grid_member: 网格成员。
    """

    grid_id: Required[str]
    grid_name: Required[str]
    grid_parent_id: Required[str]
    grid_admin: Required[list[str]]
    grid_member: list[str]


class UpdateCataBody(TypedDict, total=False):
    """修改事件类别的 JSON 业务字段.

    Attributes:
        category_id: 类目 ID。
        category_name: 类目名称。
        level: 层级。
        parent_category_id: 父类目 ID。
    """

    category_id: Required[str]
    category_name: Required[str]
    level: Required[int]
    parent_category_id: str


class UpdateResponse(StatusResponse):
    """编辑网格的返回字段.

    Attributes:
        invalid_user_ids: 不合法的userid。协议字段为 invalid_userids。
    """

    invalid_user_ids: JSONValue = Field(
        None, alias="invalid_userids", description="不合法的userid"
    )
