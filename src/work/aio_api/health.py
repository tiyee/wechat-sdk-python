# Generated from src/work/api/health.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.health import (
    GetHealthReportStatBody,
    GetHealthReportStatResponse,
    GetReportAnswerBody,
    GetReportAnswerResponse,
    GetReportJobIdsBody,
    GetReportJobIdsResponse,
    GetReportJobInfoBody,
    GetReportJobInfoResponse,
)


class HealthAPI(WorkAPI):
    async def get_health_report_stat(
        self, **fields: Unpack[GetHealthReportStatBody]
    ) -> GetHealthReportStatResponse:
        """接口英文名：get_health_report_stat

        该接口用于获取健康上报使用统计。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetHealthReportStatBody]
        :returns: GetHealthReportStatResponse 对象，保留微信返回的业务字段。
        :rtype: GetHealthReportStatResponse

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
        """接口英文名：get_report_answer

        该接口用于获取用户填写答案。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetReportAnswerBody]
        :returns: GetReportAnswerResponse 对象，保留微信返回的业务字段。
        :rtype: GetReportAnswerResponse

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
        """接口英文名：get_report_job_info

        该接口用于获取健康上报任务详情。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetReportJobInfoBody]
        :returns: GetReportJobInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetReportJobInfoResponse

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
        """接口英文名：get_report_jobids

        该接口用于获取健康上报任务ID列表。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetReportJobIdsBody]
        :returns: GetReportJobIdsResponse 对象，保留微信返回的业务字段。
        :rtype: GetReportJobIdsResponse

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
