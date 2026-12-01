from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class AddBody(TypedDict, total=False):
    """添加接待人员的 JSON 业务字段。"""

    open_kf_id: Required[Annotated[JSONValue, Field(alias="open_kfid")]]
    user_id_list: Annotated[list[JSONValue], Field(alias="userid_list")]
    department_id_list: list[JSONValue]


class AddResponse(StatusResponse):
    """添加接待人员的返回字段。"""

    result_list: JSONValue = Field(None, description="操作结果")


class DelBody(TypedDict, total=False):
    """删除接待人员的 JSON 业务字段。"""

    open_kf_id: Required[Annotated[JSONValue, Field(alias="open_kfid")]]
    user_id_list: Annotated[list[JSONValue], Field(alias="userid_list")]
    department_id_list: list[JSONValue]


class DelResponse(StatusResponse):
    """删除接待人员的返回字段。"""

    result_list: JSONValue = Field(None, description="操作结果")


class ListResponse(StatusResponse):
    """获取接待人员列表的返回字段。"""

    servicer_list: JSONValue = Field(None, description="客服账号的接待人员列表")
