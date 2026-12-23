"""企业微信学校用户的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse


class BatchCreateParentBody(TypedDict, total=False):
    """批量创建家长的 JSON 业务字段.

    Attributes:
        parents: 家长列表。
    """

    parents: Required[list[JSONObject]]


class BatchCreateParentResponse(StatusResponse):
    """批量创建家长的返回字段.

    Attributes:
        result_list: 失败列表。
    """

    result_list: JSONValue = Field(None, description="失败列表")


class BatchCreateStudentBody(TypedDict, total=False):
    """批量创建学生的 JSON 业务字段.

    Attributes:
        students: 学生列表。
    """

    students: Required[list[JSONObject]]


class BatchCreateStudentResponse(StatusResponse):
    """批量创建学生的返回字段.

    Attributes:
        result_list: 失败的学生列表。
    """

    result_list: JSONValue = Field(None, description="失败的学生列表")


class BatchDeleteParentBody(TypedDict, total=False):
    """批量删除家长的 JSON 业务字段.

    Attributes:
        user_id_list: 用户 ID 列表。协议字段为 useridlist。
    """

    user_id_list: Required[Annotated[list[str], Field(alias="useridlist")]]


class BatchDeleteParentResponse(StatusResponse):
    """批量删除家长的返回字段.

    Attributes:
        result_list: 批量操作结果。
    """

    result_list: JSONValue = Field(None, description="批量操作结果")


class BatchDeleteStudentBody(TypedDict, total=False):
    """批量删除学生的 JSON 业务字段.

    Attributes:
        user_id_list: 用户 ID 列表。协议字段为 useridlist。
    """

    user_id_list: Required[Annotated[list[str], Field(alias="useridlist")]]


class BatchDeleteStudentResponse(StatusResponse):
    """批量删除学生的返回字段.

    Attributes:
        result_list: 批量操作结果。
    """

    result_list: JSONValue = Field(None, description="批量操作结果")


class BatchUpdateParentBody(TypedDict, total=False):
    """批量更新家长的 JSON 业务字段.

    Attributes:
        parents: 家长列表。
    """

    parents: Required[list[JSONObject]]


class BatchUpdateParentResponse(StatusResponse):
    """批量更新家长的返回字段.

    Attributes:
        result_list: 失败的学生列表。
    """

    result_list: JSONValue = Field(None, description="失败的学生列表")


class BatchUpdateStudentBody(TypedDict, total=False):
    """批量更新学生的 JSON 业务字段.

    Attributes:
        students: 学生列表。
    """

    students: Required[list[JSONObject]]


class BatchUpdateStudentResponse(StatusResponse):
    """批量更新学生的返回字段.

    Attributes:
        result_list: 失败的学生列表。
    """

    result_list: JSONValue = Field(None, description="失败的学生列表")


class CreateParentBody(TypedDict, total=False):
    """创建家长的 JSON 业务字段.

    Attributes:
        parent_user_id: 家长用户 ID。协议字段为 parent_userid。
        mobile: 手机号。
        to_invite: 是否向新成员发送邀请。
        children: 子项。
    """

    parent_user_id: Required[Annotated[str, Field(alias="parent_userid")]]
    mobile: Required[str]
    to_invite: bool
    children: Required[list[JSONObject]]


class CreateStudentBody(TypedDict, total=False):
    """创建学生的 JSON 业务字段.

    Attributes:
        student_user_id: 学生用户 ID。协议字段为 student_userid。
        mobile: 手机号。
        to_invite: 是否向新成员发送邀请。
        name: 名称。
        department: 部门。
    """

    student_user_id: Required[Annotated[str, Field(alias="student_userid")]]
    mobile: str
    to_invite: bool
    name: Required[str]
    department: Required[list[int]]


class GetHealthQrCodeBody(TypedDict, total=False):
    """获取企业成员健康码的 JSON 业务字段.

    Attributes:
        type: 类型。
        user_ids: 用户 ID 集合。协议字段为 userids。
    """

    type: Required[int]
    user_ids: Required[Annotated[list[str], Field(alias="userids")]]


class GetHealthQrCodeResponse(StatusResponse):
    """获取企业成员健康码的返回字段.

    Attributes:
        result_list: 二维码列表。
    """

    result_list: JSONValue = Field(None, description="二维码列表")


class GetResponse(StatusResponse):
    """读取学生或家长的返回字段.

    Attributes:
        user_type: 用户类型:1表示学生，2表示家长。
        student: 学生字段，user_type为1时返回该字段。
        parent: 学生家长，user_type为2时返回该字段。
    """

    user_type: JSONValue = Field(None, description="用户类型:1表示学生，2表示家长")
    student: JSONValue = Field(None, description="学生字段，user_type为1时返回该字段")
    parent: JSONValue = Field(None, description="学生家长，user_type为2时返回该字段")


class GetTeacherCustomizeHealthInfoBody(TypedDict, total=False):
    """获取企业成员健康信息的 JSON 业务字段.

    Attributes:
        date: 日期。
        next_key: 下一页查询键。
        limit: 每页返回数量上限。
    """

    date: Required[str]
    next_key: str
    limit: int


class GetTeacherCustomizeHealthInfoResponse(StatusResponse):
    """获取企业成员健康信息的返回字段.

    Attributes:
        health_infos: 健康信息列表。
        question_templates: 问题模板列表。
        template_id: 该问题模版的id，可以通过该id判断问题是否有更新。
        ending: 是否结束。
        next_key: 当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取。
    """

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
    """获取部门家长详情的返回字段.

    Attributes:
        parents: 家长列表。
    """

    parents: JSONValue = Field(None, description="parents")


class ListResponse(StatusResponse):
    """获取部门学生详情的返回字段.

    Attributes:
        students: 学生列表。
    """

    students: JSONValue = Field(None, description="学生列表")


class UpdateParentBody(TypedDict, total=False):
    """更新家长的 JSON 业务字段.

    Attributes:
        parent_user_id: 家长用户 ID。协议字段为 parent_userid。
        new_parent_user_id: 新家长用户 ID。协议字段为 new_parent_userid。
        mobile: 手机号。
        children: 子项。
    """

    parent_user_id: Required[Annotated[str, Field(alias="parent_userid")]]
    new_parent_user_id: Annotated[str, Field(alias="new_parent_userid")]
    mobile: str
    children: list[JSONObject]


class UpdateStudentBody(TypedDict, total=False):
    """更新学生的 JSON 业务字段.

    Attributes:
        student_user_id: 学生用户 ID。协议字段为 student_userid。
        mobile: 手机号。
        new_student_user_id: 新学生用户 ID。协议字段为 new_student_userid。
        name: 名称。
        department: 部门。
    """

    student_user_id: Required[Annotated[str, Field(alias="student_userid")]]
    mobile: str
    new_student_user_id: Annotated[str, Field(alias="new_student_userid")]
    name: str
    department: list[int]


GetHealthQrcodeBody = GetHealthQrCodeBody
GetHealthQrcodeResponse = GetHealthQrCodeResponse
