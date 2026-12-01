from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class BatchCreateParentBody(TypedDict, total=False):
    """批量创建家长的 JSON 业务字段。"""

    parents: Required[list[JSONValue]]


class BatchCreateParentResponse(StatusResponse):
    """批量创建家长的返回字段。"""

    result_list: JSONValue = Field(None, description="失败列表")


class BatchCreateStudentBody(TypedDict, total=False):
    """批量创建学生的 JSON 业务字段。"""

    students: Required[list[JSONValue]]


class BatchCreateStudentResponse(StatusResponse):
    """批量创建学生的返回字段。"""

    result_list: JSONValue = Field(None, description="失败的学生列表")


class BatchDeleteParentBody(TypedDict, total=False):
    """批量删除家长的 JSON 业务字段。"""

    user_id_list: Required[Annotated[list[JSONValue], Field(alias="useridlist")]]


class BatchDeleteParentResponse(StatusResponse):
    """批量删除家长的返回字段。"""

    result_list: JSONValue = Field(None, description="批量操作结果")


class BatchDeleteStudentBody(TypedDict, total=False):
    """批量删除学生的 JSON 业务字段。"""

    user_id_list: Required[Annotated[list[JSONValue], Field(alias="useridlist")]]


class BatchDeleteStudentResponse(StatusResponse):
    """批量删除学生的返回字段。"""

    result_list: JSONValue = Field(None, description="批量操作结果")


class BatchUpdateParentBody(TypedDict, total=False):
    """批量更新家长的 JSON 业务字段。"""

    parents: Required[list[JSONValue]]


class BatchUpdateParentResponse(StatusResponse):
    """批量更新家长的返回字段。"""

    result_list: JSONValue = Field(None, description="失败的学生列表")


class BatchUpdateStudentBody(TypedDict, total=False):
    """批量更新学生的 JSON 业务字段。"""

    students: Required[list[JSONValue]]


class BatchUpdateStudentResponse(StatusResponse):
    """批量更新学生的返回字段。"""

    result_list: JSONValue = Field(None, description="失败的学生列表")


class CreateParentBody(TypedDict, total=False):
    """创建家长的 JSON 业务字段。"""

    parent_user_id: Required[Annotated[JSONValue, Field(alias="parent_userid")]]
    mobile: Required[JSONValue]
    to_invite: JSONValue
    children: Required[list[JSONValue]]


class CreateStudentBody(TypedDict, total=False):
    """创建学生的 JSON 业务字段。"""

    student_user_id: Required[Annotated[JSONValue, Field(alias="student_userid")]]
    mobile: JSONValue
    to_invite: JSONValue
    name: Required[JSONValue]
    department: Required[list[JSONValue]]


class GetHealthQrCodeBody(TypedDict, total=False):
    """获取企业成员健康码的 JSON 业务字段。"""

    type: Required[JSONValue]
    user_ids: Required[Annotated[list[JSONValue], Field(alias="userids")]]


class GetHealthQrCodeResponse(StatusResponse):
    """获取企业成员健康码的返回字段。"""

    result_list: JSONValue = Field(None, description="二维码列表")


class GetResponse(StatusResponse):
    """读取学生或家长的返回字段。"""

    user_type: JSONValue = Field(None, description="用户类型:1表示学生，2表示家长")
    student: JSONValue = Field(None, description="学生字段，user_type为1时返回该字段")
    parent: JSONValue = Field(None, description="学生家长，user_type为2时返回该字段")


class GetTeacherCustomizeHealthInfoBody(TypedDict, total=False):
    """获取企业成员健康信息的 JSON 业务字段。"""

    date: Required[JSONValue]
    next_key: JSONValue
    limit: JSONValue


class GetTeacherCustomizeHealthInfoResponse(StatusResponse):
    """获取企业成员健康信息的返回字段。"""

    health_infos: JSONValue = Field(None, description="health_infos")
    question_templates: JSONValue = Field(None, description="question_templates")
    template_id: JSONValue = Field(
        None, description="该问题模版的id，可以通过该id判断问题是否有更新"
    )
    ending: JSONValue = Field(None, description="是否结束")
    next_key: JSONValue = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取",
    )


class ListParentResponse(StatusResponse):
    """获取部门家长详情的返回字段。"""

    parents: JSONValue = Field(None, description="parents")


class ListResponse(StatusResponse):
    """获取部门学生详情的返回字段。"""

    students: JSONValue = Field(None, description="学生列表")


class UpdateParentBody(TypedDict, total=False):
    """更新家长的 JSON 业务字段。"""

    parent_user_id: Required[Annotated[JSONValue, Field(alias="parent_userid")]]
    new_parent_user_id: Annotated[JSONValue, Field(alias="new_parent_userid")]
    mobile: JSONValue
    children: list[JSONValue]


class UpdateStudentBody(TypedDict, total=False):
    """更新学生的 JSON 业务字段。"""

    student_user_id: Required[Annotated[JSONValue, Field(alias="student_userid")]]
    mobile: JSONValue
    new_student_user_id: Annotated[JSONValue, Field(alias="new_student_userid")]
    name: JSONValue
    department: list[JSONValue]


GetHealthQrcodeBody = GetHealthQrCodeBody
GetHealthQrcodeResponse = GetHealthQrCodeResponse
