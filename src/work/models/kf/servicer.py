"""企业微信客服接待人员的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONValue, StatusResponse


class AddBody(TypedDict, total=False):
    """添加接待人员的 JSON 业务字段.

    Attributes:
        open_kf_id: 客服账号 ID。协议字段为 open_kfid。
        user_id_list: 用户 ID 列表。协议字段为 userid_list。
        department_id_list: 部门 ID 列表。
    """

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]
    user_id_list: Annotated[list[str], Field(alias="userid_list")]
    department_id_list: list[int]


class AddResponse(StatusResponse):
    """添加接待人员的返回字段.

    Attributes:
        result_list: 操作结果。
    """

    result_list: JSONValue = Field(None, description="操作结果")


class DelBody(TypedDict, total=False):
    """删除接待人员的 JSON 业务字段.

    Attributes:
        open_kf_id: 客服账号 ID。协议字段为 open_kfid。
        user_id_list: 用户 ID 列表。协议字段为 userid_list。
        department_id_list: 部门 ID 列表。
    """

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]
    user_id_list: Annotated[list[str], Field(alias="userid_list")]
    department_id_list: list[int]


class DelResponse(StatusResponse):
    """删除接待人员的返回字段.

    Attributes:
        result_list: 操作结果。
    """

    result_list: JSONValue = Field(None, description="操作结果")


class ListResponse(StatusResponse):
    """获取接待人员列表的返回字段.

    Attributes:
        servicer_list: 客服账号的接待人员列表。
    """

    servicer_list: JSONValue = Field(None, description="客服账号的接待人员列表")
