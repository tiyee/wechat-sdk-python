from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, StatusResponse


class ApproveBody(TypedDict, total=False):
    """审批网络研讨会报名信息的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    enroll_id_list: Required[list[str]]
    action: Required[int]


class ApproveResponse(StatusResponse):
    """审批网络研讨会报名信息的返回字段。"""

    handled_count: Optional[int] = Field(None, description="成功处理的数量")


class DeleteBody(TypedDict, total=False):
    """删除网络研讨会报名信息的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    enroll_id_list: Required[list[JSONObject]]


class DeleteResponse(StatusResponse):
    """删除网络研讨会报名信息的返回字段。"""

    total_count: Optional[int] = Field(None, description="成功删除的报名信息数量")


class GetConfigBody(TypedDict, total=False):
    """获取网络研讨会报名配置的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class GetConfigResponse(StatusResponse):
    """获取网络研讨会报名配置的返回字段。"""

    approve_type: Optional[int] = Field(None, description="审批类型：")
    is_collect_question: Optional[int] = Field(None, description="是否收集问题：")
    no_registration_needed_for_staff: Optional[bool] = Field(
        None, description="本企业成员无需报名："
    )
    question_list: Optional[list[JSONObject]] = Field(
        None, description="报名问题列表，详见Question"
    )


class ImportBody(TypedDict, total=False):
    """导入网络研讨会报名信息的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    enroll_list: Required[list[JSONObject]]


class ImportResponse(StatusResponse):
    """导入网络研讨会报名信息的返回字段。"""

    total_count: Optional[int] = Field(None, description="成功导入的报名信息条数")
    enroll_list: Optional[list[JSONObject]] = Field(None, description="报名成员列表")


class ListBody(TypedDict, total=False):
    """获取网络研讨会报名信息的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    status: int
    cursor: str
    limit: int


class ListResponse(StatusResponse):
    """获取网络研讨会报名信息的返回字段。"""

    has_more: Optional[bool] = Field(None, description="是否还有待拉取的成员列表")
    next_cursor: Optional[str] = Field(
        None, description="分页用，下一次拉取列表将该字段填入cursor字段"
    )
    enroll_list: Optional[list[JSONObject]] = Field(
        None, description="当前页的报名列表"
    )


class QueryByTmpOpenIdBody(TypedDict, total=False):
    """获取网络研讨会成员报名 ID的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    sorting_rules: int
    tmp_open_id_list: Required[Annotated[list[str], Field(alias="tmp_openid_list")]]


class QueryByTmpOpenIdResponse(StatusResponse):
    """获取网络研讨会成员报名 ID的返回字段。"""

    enroll_id_list: Optional[list[JSONObject]] = Field(
        None,
        description="成员报名 ID 数组，仅返回已报名成员的报名 ID，若传入的成员无人报名，则无该字段",
    )


class SetConfigBody(TypedDict, total=False):
    """修改网络研讨会报名配置的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    approve_type: int
    is_collect_question: int
    no_registration_needed_for_staff: bool
    question_list: list[JSONObject]


class SetConfigResponse(StatusResponse):
    """修改网络研讨会报名配置的返回字段。"""

    question_count: Optional[int] = Field(
        None, description="报名问题数量，不收集问题时该字段返回0"
    )


QueryByTmpOpenidBody = QueryByTmpOpenIdBody
QueryByTmpOpenidResponse = QueryByTmpOpenIdResponse
