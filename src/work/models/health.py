from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class GetHealthReportStatBody(TypedDict, total=False):
    """获取健康上报使用统计的 JSON 业务字段。"""

    date: Required[JSONValue]


class GetHealthReportStatResponse(StatusResponse):
    """获取健康上报使用统计的返回字段。"""

    pv: JSONValue = Field(None, description="应用使用次数")
    uv: JSONValue = Field(None, description="应用使用成员数")


class GetReportAnswerBody(TypedDict, total=False):
    """获取用户填写答案的 JSON 业务字段。"""

    job_id: Required[Annotated[JSONValue, Field(alias="jobid")]]
    date: Required[JSONValue]
    offset: JSONValue
    limit: JSONValue


class GetReportAnswerResponse(StatusResponse):
    """获取用户填写答案的返回字段。"""

    answers: JSONValue = Field(None, description="答案列表")


class GetReportJobInfoBody(TypedDict, total=False):
    """获取健康上报任务详情的 JSON 业务字段。"""

    job_id: Required[Annotated[JSONValue, Field(alias="jobid")]]
    date: Required[JSONValue]


class GetReportJobInfoResponse(StatusResponse):
    """获取健康上报任务详情的返回字段。"""

    job_info: JSONValue = Field(None, description="job_info")


class GetReportJobIdsBody(TypedDict, total=False):
    """获取健康上报任务ID列表的 JSON 业务字段。"""

    offset: JSONValue
    limit: JSONValue


class GetReportJobIdsResponse(StatusResponse):
    """获取健康上报任务ID列表的返回字段。"""

    ending: JSONValue = Field(None, description="是否结束")
    job_ids: JSONValue = Field(None, alias="jobids", description="任务id")


GetReportJobidsBody = GetReportJobIdsBody
GetReportJobidsResponse = GetReportJobIdsResponse
