"""企业微信健康的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONValue, StatusResponse


class GetHealthReportStatBody(TypedDict, total=False):
    """获取健康上报使用统计的 JSON 业务字段.

    Attributes:
        date: 日期。
    """

    date: Required[str]


class GetHealthReportStatResponse(StatusResponse):
    """获取健康上报使用统计的返回字段.

    Attributes:
        pv: 应用使用次数。
        uv: 应用使用成员数。
    """

    pv: JSONValue = Field(None, description="应用使用次数")
    uv: JSONValue = Field(None, description="应用使用成员数")


class GetReportAnswerBody(TypedDict, total=False):
    """获取用户填写答案的 JSON 业务字段.

    Attributes:
        job_id: 任务 ID。协议字段为 jobid。
        date: 日期。
        offset: 分页偏移量。
        limit: 每页返回数量上限。
    """

    job_id: Required[Annotated[str, Field(alias="jobid")]]
    date: Required[str]
    offset: int
    limit: int


class GetReportAnswerResponse(StatusResponse):
    """获取用户填写答案的返回字段.

    Attributes:
        answers: 答案列表。
    """

    answers: JSONValue = Field(None, description="答案列表")


class GetReportJobInfoBody(TypedDict, total=False):
    """获取健康上报任务详情的 JSON 业务字段.

    Attributes:
        job_id: 任务 ID。协议字段为 jobid。
        date: 日期。
    """

    job_id: Required[Annotated[str, Field(alias="jobid")]]
    date: Required[str]


class GetReportJobInfoResponse(StatusResponse):
    """获取健康上报任务详情的返回字段.

    Attributes:
        job_info: 任务信息。
    """

    job_info: JSONValue = Field(None, description="job_info")


class GetReportJobIdsBody(TypedDict, total=False):
    """获取健康上报任务ID列表的 JSON 业务字段.

    Attributes:
        offset: 分页偏移量。
        limit: 每页返回数量上限。
    """

    offset: int
    limit: int


class GetReportJobIdsResponse(StatusResponse):
    """获取健康上报任务ID列表的返回字段.

    Attributes:
        ending: 是否结束。
        job_ids: 任务id。协议字段为 jobids。
    """

    ending: JSONValue = Field(None, description="是否结束")
    job_ids: JSONValue = Field(None, alias="jobids", description="任务id")


GetReportJobidsBody = GetReportJobIdsBody
GetReportJobidsResponse = GetReportJobIdsResponse
