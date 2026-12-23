# Generated from src/work/api/health.py by tools/generate_aio_api.py.
"""企业微信健康接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from .._field_names import wire_body
from ..models.health import (
    GetHealthReportStatBody,
    GetHealthReportStatResponse,
    GetReportAnswerBody,
    GetReportAnswerResponse,
    GetReportJobIdsBody,
    GetReportJobIdsResponse,
    GetReportJobInfoBody,
    GetReportJobInfoResponse,
)
from . import WorkAPI


class HealthAPI(WorkAPI):
    """企业微信健康接口."""

    async def get_health_report_stat(
        self, **fields: Unpack[GetHealthReportStatBody]
    ) -> GetHealthReportStatResponse:
        """接口英文名：get_health_report_stat.

        该接口用于获取健康上报使用统计。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[GetHealthReportStatBody]): 必填参数为 date。按 GetHealthReportStatBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetHealthReportStatResponse: 包含 pv、uv。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93676
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/health/get_health_report_stat",
            json=self._checked_body(GetHealthReportStatBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetHealthReportStatResponse),
        )

    async def get_report_answer(
        self, **fields: Unpack[GetReportAnswerBody]
    ) -> GetReportAnswerResponse:
        """接口英文名：get_report_answer.

        该接口用于获取用户填写答案。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[GetReportAnswerBody]): 必填参数为 job_id、date。按 GetReportAnswerBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetReportAnswerResponse: 包含 answers。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93679
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/health/get_report_answer",
            json=self._checked_body(GetReportAnswerBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetReportAnswerResponse),
        )

    async def get_report_job_info(
        self, **fields: Unpack[GetReportJobInfoBody]
    ) -> GetReportJobInfoResponse:
        """接口英文名：get_report_job_info.

        该接口用于获取健康上报任务详情。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[GetReportJobInfoBody]): 必填参数为 job_id、date。按 GetReportJobInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetReportJobInfoResponse: 包含 job_info。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93678
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/health/get_report_job_info",
            json=self._checked_body(GetReportJobInfoBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetReportJobInfoResponse),
        )

    async def get_report_job_ids(
        self, **fields: Unpack[GetReportJobIdsBody]
    ) -> GetReportJobIdsResponse:
        """接口英文名：get_report_jobids.

        该接口用于获取健康上报任务ID列表。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[GetReportJobIdsBody]): 按 GetReportJobIdsBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetReportJobIdsResponse: 包含 ending、job_ids。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93677
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/health/get_report_jobids",
            json=wire_body(GetReportJobIdsBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetReportJobIdsResponse),
        )

    get_report_jobids = get_report_job_ids
