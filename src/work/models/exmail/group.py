"""企业微信邮箱邮件组的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse


class CreateBody(TypedDict, total=False):
    """创建邮件群组的 JSON 业务字段.

    Attributes:
        group_id: 分组 ID。协议字段为 groupid。
        group_name: 分组名称。协议字段为 groupname。
        email_list: 邮箱列表。
        tag_list: 标签列表。
        department_list: 部门列表。
        group_list: 分组列表。
        allow_type: 允许类型。
        allow_email_list: 允许的邮箱列表。协议字段为 allow_emaillist。
        allow_department_list: 允许的部门列表。协议字段为 allow_departmentlist。
        allow_tag_list: 允许的标签列表。协议字段为 allow_taglist。
    """

    group_id: Required[Annotated[str, Field(alias="groupid")]]
    group_name: Required[Annotated[str, Field(alias="groupname")]]
    email_list: JSONObject
    tag_list: JSONObject
    department_list: JSONObject
    group_list: JSONObject
    allow_type: int
    allow_email_list: Annotated[JSONObject, Field(alias="allow_emaillist")]
    allow_department_list: Annotated[JSONObject, Field(alias="allow_departmentlist")]
    allow_tag_list: Annotated[JSONObject, Field(alias="allow_taglist")]


class DeleteBody(TypedDict, total=False):
    """删除邮件群组的 JSON 业务字段.

    Attributes:
        group_id: 分组 ID。协议字段为 groupid。
    """

    group_id: Required[Annotated[str, Field(alias="groupid")]]


class GetResponse(StatusResponse):
    """获取邮件群组详情的返回字段.

    Attributes:
        group_id: 邮件群组ID，邮箱格式。协议字段为 groupid。
        group_name: 邮件群组名称。协议字段为 groupname。
        email_list: 群组内成员邮箱地址。
        tag_list: 群组内包含的标签ID。
        department_list: 群组内包含的部门ID。
        group_list: 群组内包含的群组邮箱ID。
        allow_type: 群组使用权限。
        allow_email_list: 允许使用群组群发的成员邮箱地址。协议字段为 allow_emaillist。
        allow_department_list: 允许使用群组群发的部门ID。协议字段为 allow_departmentlist。
        allow_tag_list: 允许使用群组群发的标签ID。协议字段为 allow_taglist。
    """

    group_id: Optional[str] = Field(
        None, alias="groupid", description="邮件群组ID，邮箱格式"
    )
    group_name: Optional[str] = Field(
        None, alias="groupname", description="邮件群组名称"
    )
    email_list: JSONValue = Field(None, description="群组内成员邮箱地址")
    tag_list: JSONValue = Field(None, description="群组内包含的标签ID")
    department_list: JSONValue = Field(None, description="群组内包含的部门ID")
    group_list: JSONValue = Field(None, description="群组内包含的群组邮箱ID")
    allow_type: Optional[int] = Field(None, description="群组使用权限")
    allow_email_list: JSONValue = Field(
        None, alias="allow_emaillist", description="允许使用群组群发的成员邮箱地址"
    )
    allow_department_list: JSONValue = Field(
        None, alias="allow_departmentlist", description="允许使用群组群发的部门ID"
    )
    allow_tag_list: JSONValue = Field(
        None, alias="allow_taglist", description="允许使用群组群发的标签ID"
    )


class SearchResponse(StatusResponse):
    """模糊搜索邮件群组的返回字段.

    Attributes:
        count: 返回条数。
        groups: 群组。
    """

    count: JSONValue = Field(None, description="返回条数")
    groups: JSONValue = Field(None, description="groups")


class UpdateBody(TypedDict, total=False):
    """更新邮件群组的 JSON 业务字段.

    Attributes:
        group_id: 分组 ID。协议字段为 groupid。
        group_name: 分组名称。协议字段为 groupname。
        email_list: 邮箱列表。
        tag_list: 标签列表。
        department_list: 部门列表。
        group_list: 分组列表。
        allow_type: 允许类型。
        allow_email_list: 允许的邮箱列表。协议字段为 allow_emaillist。
        allow_department_list: 允许的部门列表。协议字段为 allow_departmentlist。
        allow_tag_list: 允许的标签列表。协议字段为 allow_taglist。
    """

    group_id: Required[Annotated[str, Field(alias="groupid")]]
    group_name: Annotated[str, Field(alias="groupname")]
    email_list: JSONObject
    tag_list: JSONObject
    department_list: JSONObject
    group_list: JSONObject
    allow_type: int
    allow_email_list: Annotated[JSONObject, Field(alias="allow_emaillist")]
    allow_department_list: Annotated[JSONObject, Field(alias="allow_departmentlist")]
    allow_tag_list: Annotated[JSONObject, Field(alias="allow_taglist")]
