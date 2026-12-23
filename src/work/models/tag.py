"""企业微信标签的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONValue
from ...core.models import StatusResponse as StatusResponse


class AddTagUsersBody(TypedDict, total=False):
    """增加标签成员的 JSON 业务字段.

    Attributes:
        tag_id: 标签 ID。协议字段为 tagid。
        user_list: 用户列表。协议字段为 userlist。
        party_list: 部门列表。协议字段为 partylist。
    """

    tag_id: Required[Annotated[int, Field(alias="tagid")]]
    user_list: Annotated[list[str], Field(alias="userlist")]
    party_list: Annotated[list[int], Field(alias="partylist")]


class CreateBody(TypedDict, total=False):
    """创建标签的 JSON 业务字段.

    Attributes:
        tag_name: 标签名称。协议字段为 tagname。
        tag_id: 标签 ID。协议字段为 tagid。
    """

    tag_name: Required[Annotated[str, Field(alias="tagname")]]
    tag_id: Annotated[int, Field(alias="tagid")]


class CreateResponse(StatusResponse):
    """创建标签的返回字段.

    Attributes:
        tag_id: 标签id。协议字段为 tagid。
    """

    tag_id: JSONValue = Field(None, alias="tagid", description="标签id")


class DelTagUsersBody(TypedDict, total=False):
    """删除标签成员的 JSON 业务字段.

    Attributes:
        tag_id: 标签 ID。协议字段为 tagid。
        user_list: 用户列表。协议字段为 userlist。
        party_list: 部门列表。协议字段为 partylist。
    """

    tag_id: Required[Annotated[int, Field(alias="tagid")]]
    user_list: Annotated[list[str], Field(alias="userlist")]
    party_list: Annotated[list[int], Field(alias="partylist")]


class GetResponse(StatusResponse):
    """获取标签成员的返回字段.

    Attributes:
        tag_name: 标签名。协议字段为 tagname。
        user_list: 标签中包含的成员列表。协议字段为 userlist。
        party_list: 标签中包含的部门id列表。协议字段为 partylist。
    """

    tag_name: JSONValue = Field(None, alias="tagname", description="标签名")
    user_list: JSONValue = Field(
        None, alias="userlist", description="标签中包含的成员列表"
    )
    party_list: JSONValue = Field(
        None, alias="partylist", description="标签中包含的部门id列表"
    )


class ListResponse(StatusResponse):
    """获取标签列表的返回字段.

    Attributes:
        tag_list: 标签列表。协议字段为 taglist。
    """

    tag_list: JSONValue = Field(None, alias="taglist", description="标签列表")


class UpdateBody(TypedDict, total=False):
    """更新标签名字的 JSON 业务字段.

    Attributes:
        tag_id: 标签 ID。协议字段为 tagid。
        tag_name: 标签名称。协议字段为 tagname。
    """

    tag_id: Required[Annotated[int, Field(alias="tagid")]]
    tag_name: Required[Annotated[str, Field(alias="tagname")]]


class TagUsersResponse(StatusResponse):
    """增加或删除标签成员的结果.

    Attributes:
        invalid_list: 用竖线分隔的无效成员账号。协议字段为 invalidlist。
        invalid_party: 无效部门 ID 列表。协议字段为 invalidparty。
    """

    invalid_list: Optional[str] = Field(
        None, alias="invalidlist", description="用竖线分隔的无效成员账号"
    )
    invalid_party: Optional[list[int]] = Field(
        None, alias="invalidparty", description="无效部门 ID 列表"
    )


AddtagusersBody = AddTagUsersBody
DeltagusersBody = DelTagUsersBody
