from typing import Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class CreateBody(TypedDict, total=False):
    """创建邮件群组的 JSON 业务字段。"""

    groupid: Required[str]
    groupname: Required[str]
    email_list: JSONObject
    tag_list: JSONObject
    department_list: JSONObject
    group_list: JSONObject
    allow_type: int
    allow_emaillist: JSONObject
    allow_departmentlist: JSONObject
    allow_taglist: JSONObject


class DeleteBody(TypedDict, total=False):
    """删除邮件群组的 JSON 业务字段。"""

    groupid: Required[str]


class GetResponse(StatusResponse):
    """获取邮件群组详情的返回字段。"""

    groupid: Optional[str] = Field(None, description="邮件群组ID，邮箱格式")
    groupname: Optional[str] = Field(None, description="邮件群组名称")
    email_list: JSONValue = Field(None, description="群组内成员邮箱地址")
    tag_list: JSONValue = Field(None, description="群组内包含的标签ID")
    department_list: JSONValue = Field(None, description="群组内包含的部门ID")
    group_list: JSONValue = Field(None, description="群组内包含的群组邮箱ID")
    allow_type: Optional[int] = Field(None, description="群组使用权限")
    allow_emaillist: JSONValue = Field(
        None, description="允许使用群组群发的成员邮箱地址"
    )
    allow_departmentlist: JSONValue = Field(
        None, description="允许使用群组群发的部门ID"
    )
    allow_taglist: JSONValue = Field(None, description="允许使用群组群发的标签ID")


class SearchResponse(StatusResponse):
    """模糊搜索邮件群组的返回字段。"""

    count: JSONValue = Field(None, description="返回条数")
    groups: JSONValue = Field(None, description="groups")


class UpdateBody(TypedDict, total=False):
    """更新邮件群组的 JSON 业务字段。"""

    groupid: Required[str]
    groupname: str
    email_list: JSONObject
    tag_list: JSONObject
    department_list: JSONObject
    group_list: JSONObject
    allow_type: int
    allow_emaillist: JSONObject
    allow_departmentlist: JSONObject
    allow_taglist: JSONObject
