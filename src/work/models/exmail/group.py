from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class CreateBody(TypedDict, total=False):
    """创建邮件群组的 JSON 业务字段。"""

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
    """删除邮件群组的 JSON 业务字段。"""

    group_id: Required[Annotated[str, Field(alias="groupid")]]


class GetResponse(StatusResponse):
    """获取邮件群组详情的返回字段。"""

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
    """模糊搜索邮件群组的返回字段。"""

    count: JSONValue = Field(None, description="返回条数")
    groups: JSONValue = Field(None, description="groups")


class UpdateBody(TypedDict, total=False):
    """更新邮件群组的 JSON 业务字段。"""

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
