from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class CreateBody(TypedDict, total=False):
    """创建公共邮箱的 JSON 业务字段。"""

    email: Required[str]
    name: Required[str]
    user_id_list: Annotated[JSONObject, Field(alias="userid_list")]
    department_list: JSONObject
    tag_list: JSONObject
    create_auth_code: int
    auth_code_info: JSONObject


class CreateResponse(StatusResponse):
    """创建公共邮箱的返回字段。"""

    id: Optional[int] = Field(None, description="公共邮箱ID")
    auth_code_id: Optional[int] = Field(
        None,
        description="客户端专用密码ID，仅当设置创建客户端专用密码的时候返回，后续可通过接口删除客户端专用密码",
    )
    auth_code: Optional[str] = Field(
        None,
        description="客户端专用密码, 仅当设置创建客户端专用密码的时候返回，该客户端专用密码仅会返回一次，请妥善存储",
    )


class DeleteAuthCodeBody(TypedDict, total=False):
    """删除客户端专用密码的 JSON 业务字段。"""

    id: Required[int]
    auth_code_id: Required[int]


class DeleteBody(TypedDict, total=False):
    """删除公共邮箱的 JSON 业务字段。"""

    id: Required[int]


class GetAuthCodeListBody(TypedDict, total=False):
    """获取客户端专用密码列表的 JSON 业务字段。"""

    id: Required[int]


class GetAuthCodeListResponse(StatusResponse):
    """获取客户端专用密码列表的返回字段。"""

    auth_code_list: JSONValue = Field(None, description="auth_code_list")


class GetBody(TypedDict, total=False):
    """获取公共邮箱详情的 JSON 业务字段。"""

    id_list: Required[list[JSONValue]]


class GetResponse(StatusResponse):
    """获取公共邮箱详情的返回字段。"""

    list: JSONValue = Field(None, description="list")


class SearchResponse(StatusResponse):
    """模糊搜索公共邮箱的返回字段。"""

    list: JSONValue = Field(None, description="list")


class UpdateBody(TypedDict, total=False):
    """更新公共邮箱的 JSON 业务字段。"""

    id: Required[int]
    name: str
    user_id_list: Annotated[JSONObject, Field(alias="userid_list")]
    department_list: JSONObject
    tag_list: JSONObject
    alias_list: JSONObject
    create_auth_code: int
    auth_code_info: JSONObject


class UpdateResponse(StatusResponse):
    """更新公共邮箱的返回字段。"""

    auth_code_id: Optional[int] = Field(
        None,
        description="客户端专用密码ID，仅当设置创建客户端专用密码的时候返回，后续可通过接口删除客户端专用密码",
    )
    auth_code: Optional[str] = Field(
        None,
        description="客户端专用密码, 仅当设置创建客户端专用密码的时候返回，该客户端专用密码仅会返回一次，请妥善存储",
    )
