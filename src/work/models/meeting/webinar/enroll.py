"""企业微信网络研讨会报名的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from .....core.models import JSONObject, StatusResponse


class ApproveBody(TypedDict, total=False):
    """审批网络研讨会报名信息的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        enroll_id_list: 报名 ID 列表。
        action: 操作。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    enroll_id_list: Required[list[str]]
    action: Required[int]


class ApproveResponse(StatusResponse):
    """审批网络研讨会报名信息的返回字段.

    Attributes:
        handled_count: 成功处理的数量。
    """

    handled_count: Optional[int] = Field(None, description="成功处理的数量")


class DeleteBody(TypedDict, total=False):
    """删除网络研讨会报名信息的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        enroll_id_list: 报名 ID 列表。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    enroll_id_list: Required[list[JSONObject]]


class DeleteResponse(StatusResponse):
    """删除网络研讨会报名信息的返回字段.

    Attributes:
        total_count: 成功删除的报名信息数量。
    """

    total_count: Optional[int] = Field(None, description="成功删除的报名信息数量")


class GetConfigBody(TypedDict, total=False):
    """获取网络研讨会报名配置的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class GetConfigResponse(StatusResponse):
    """获取网络研讨会报名配置的返回字段.

    Attributes:
        approve_type: 审批类型。
        is_collect_question: 是否收集问题。
        no_registration_needed_for_staff: 本企业成员无需报名。
        question_list: 报名问题列表，详见Question。
    """

    approve_type: Optional[int] = Field(None, description="审批类型：")
    is_collect_question: Optional[int] = Field(None, description="是否收集问题：")
    no_registration_needed_for_staff: Optional[bool] = Field(
        None, description="本企业成员无需报名："
    )
    question_list: Optional[list[JSONObject]] = Field(
        None, description="报名问题列表，详见Question"
    )


class ImportBody(TypedDict, total=False):
    """导入网络研讨会报名信息的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        enroll_list: 报名列表。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    enroll_list: Required[list[JSONObject]]


class ImportResponse(StatusResponse):
    """导入网络研讨会报名信息的返回字段.

    Attributes:
        total_count: 成功导入的报名信息条数。
        enroll_list: 报名成员列表。
    """

    total_count: Optional[int] = Field(None, description="成功导入的报名信息条数")
    enroll_list: Optional[list[JSONObject]] = Field(None, description="报名成员列表")


class ListBody(TypedDict, total=False):
    """获取网络研讨会报名信息的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        status: 状态。
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    status: int
    cursor: str
    limit: int


class ListResponse(StatusResponse):
    """获取网络研讨会报名信息的返回字段.

    Attributes:
        has_more: 是否还有待拉取的成员列表。
        next_cursor: 分页用，下一次拉取列表将该字段填入cursor字段。
        enroll_list: 当前页的报名列表。
    """

    has_more: Optional[bool] = Field(None, description="是否还有待拉取的成员列表")
    next_cursor: Optional[str] = Field(
        None, description="分页用，下一次拉取列表将该字段填入cursor字段"
    )
    enroll_list: Optional[list[JSONObject]] = Field(
        None, description="当前页的报名列表"
    )


class QueryByTmpOpenIdBody(TypedDict, total=False):
    """获取网络研讨会成员报名 ID的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        sorting_rules: 排序规则。
        tmp_open_id_list: 临时 OpenID 列表。协议字段为 tmp_openid_list。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    sorting_rules: int
    tmp_open_id_list: Required[Annotated[list[str], Field(alias="tmp_openid_list")]]


class QueryByTmpOpenIdResponse(StatusResponse):
    """获取网络研讨会成员报名 ID的返回字段.

    Attributes:
        enroll_id_list: 成员报名 ID 数组，仅返回已报名成员的报名 ID，若传入的成员无人报名，则无该字段。
    """

    enroll_id_list: Optional[list[JSONObject]] = Field(
        None,
        description="成员报名 ID 数组，仅返回已报名成员的报名 ID，若传入的成员无人报名，则无该字段",
    )


class SetConfigBody(TypedDict, total=False):
    """修改网络研讨会报名配置的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        approve_type: 审批类型。
        is_collect_question: 是否收集问题。
        no_registration_needed_for_staff: 内部成员是否免报名。
        question_list: 问题列表。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    approve_type: int
    is_collect_question: int
    no_registration_needed_for_staff: bool
    question_list: list[JSONObject]


class SetConfigResponse(StatusResponse):
    """修改网络研讨会报名配置的返回字段.

    Attributes:
        question_count: 报名问题数量，不收集问题时该字段返回0。
    """

    question_count: Optional[int] = Field(
        None, description="报名问题数量，不收集问题时该字段返回0"
    )


QueryByTmpOpenidBody = QueryByTmpOpenIdBody
QueryByTmpOpenidResponse = QueryByTmpOpenIdResponse
