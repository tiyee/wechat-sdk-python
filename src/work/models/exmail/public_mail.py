"""企业微信邮箱公共邮箱的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse


class CreateBody(TypedDict, total=False):
    """创建公共邮箱的 JSON 业务字段.

    Attributes:
        email: 邮箱地址。
        name: 名称。
        user_id_list: 用户 ID 列表。协议字段为 userid_list。
        department_list: 部门列表。
        tag_list: 标签列表。
        create_auth_code: 创建授权码。
        auth_code_info: 授权码信息。
    """

    email: Required[str]
    name: Required[str]
    user_id_list: Annotated[JSONObject, Field(alias="userid_list")]
    department_list: JSONObject
    tag_list: JSONObject
    create_auth_code: int
    auth_code_info: JSONObject


class CreateResponse(StatusResponse):
    """创建公共邮箱的返回字段.

    Attributes:
        id: 公共邮箱ID。
        auth_code_id: 客户端专用密码ID，仅当设置创建客户端专用密码的时候返回，后续可通过接口删除客户端专用密码。
        auth_code: 客户端专用密码, 仅当设置创建客户端专用密码的时候返回，该客户端专用密码仅会返回一次，请妥善存储。
    """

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
    """删除客户端专用密码的 JSON 业务字段.

    Attributes:
        id: 标识符。
        auth_code_id: 授权码 ID。
    """

    id: Required[int]
    auth_code_id: Required[int]


class DeleteBody(TypedDict, total=False):
    """删除公共邮箱的 JSON 业务字段.

    Attributes:
        id: 标识符。
    """

    id: Required[int]


class GetAuthCodeListBody(TypedDict, total=False):
    """获取客户端专用密码列表的 JSON 业务字段.

    Attributes:
        id: 标识符。
    """

    id: Required[int]


class GetAuthCodeListResponse(StatusResponse):
    """获取客户端专用密码列表的返回字段.

    Attributes:
        auth_code_list: 授权编码列表。
    """

    auth_code_list: JSONValue = Field(None, description="auth_code_list")


class GetBody(TypedDict, total=False):
    """获取公共邮箱详情的 JSON 业务字段.

    Attributes:
        id_list: 标识列表。
    """

    id_list: Required[list[int]]


class GetResponse(StatusResponse):
    """获取公共邮箱详情的返回字段.

    Attributes:
        list: 列表内容。
    """

    list: JSONValue = Field(None, description="list")


class SearchResponse(StatusResponse):
    """模糊搜索公共邮箱的返回字段.

    Attributes:
        list: 列表内容。
    """

    list: JSONValue = Field(None, description="list")


class UpdateBody(TypedDict, total=False):
    """更新公共邮箱的 JSON 业务字段.

    Attributes:
        id: 标识符。
        name: 名称。
        user_id_list: 用户 ID 列表。协议字段为 userid_list。
        department_list: 部门列表。
        tag_list: 标签列表。
        alias_list: 别名列表。
        create_auth_code: 创建授权码。
        auth_code_info: 授权码信息。
    """

    id: Required[int]
    name: str
    user_id_list: Annotated[JSONObject, Field(alias="userid_list")]
    department_list: JSONObject
    tag_list: JSONObject
    alias_list: JSONObject
    create_auth_code: int
    auth_code_info: JSONObject


class UpdateResponse(StatusResponse):
    """更新公共邮箱的返回字段.

    Attributes:
        auth_code_id: 客户端专用密码ID，仅当设置创建客户端专用密码的时候返回，后续可通过接口删除客户端专用密码。
        auth_code: 客户端专用密码, 仅当设置创建客户端专用密码的时候返回，该客户端专用密码仅会返回一次，请妥善存储。
    """

    auth_code_id: Optional[int] = Field(
        None,
        description="客户端专用密码ID，仅当设置创建客户端专用密码的时候返回，后续可通过接口删除客户端专用密码",
    )
    auth_code: Optional[str] = Field(
        None,
        description="客户端专用密码, 仅当设置创建客户端专用密码的时候返回，该客户端专用密码仅会返回一次，请妥善存储",
    )
