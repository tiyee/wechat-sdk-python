# Generated from src/work/api/security/vip.py by tools/generate_aio_api.py.
"""企业微信安全高级功能账号接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ..._field_names import wire_body
from ...models.security.vip import (
    BatchAddJobResultBody,
    BatchAddJobResultResponse,
    BatchDelJobResultBody,
    BatchDelJobResultResponse,
    ListBody,
    ListResponse,
    SubmitBatchAddJobBody,
    SubmitBatchAddJobResponse,
    SubmitBatchDelJobBody,
    SubmitBatchDelJobResponse,
)
from .. import WorkAPI


class VipAPI(WorkAPI):
    """企业微信安全高级功能账号接口."""

    async def batch_add_job_result(
        self, **fields: Unpack[BatchAddJobResultBody]
    ) -> BatchAddJobResultResponse:
        """接口英文名：batch_add_job_result.

        该接口用于查询分配高级功能账号结果。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[BatchAddJobResultBody]): 必填参数为 job_id。按 BatchAddJobResultBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            BatchAddJobResultResponse: 包含 job_result。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99503
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/security/vip/batch_add_job_result",
            json=self._checked_body(BatchAddJobResultBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(BatchAddJobResultResponse),
        )

    async def batch_del_job_result(
        self, **fields: Unpack[BatchDelJobResultBody]
    ) -> BatchDelJobResultResponse:
        """接口英文名：batch_del_job_result.

        该接口用于查询取消高级功能账号结果。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[BatchDelJobResultBody]): 必填参数为 job_id。按 BatchDelJobResultBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            BatchDelJobResultResponse: 包含 job_result。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99505
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/security/vip/batch_del_job_result",
            json=self._checked_body(BatchDelJobResultBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(BatchDelJobResultResponse),
        )

    async def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取高级功能账号列表。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[ListBody]): 按 ListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListResponse: 包含 has_more、next_cursor、user_id_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99506
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/security/vip/list",
            json=wire_body(ListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListResponse),
        )

    async def submit_batch_add_job(
        self, **fields: Unpack[SubmitBatchAddJobBody]
    ) -> SubmitBatchAddJobResponse:
        """接口英文名：submit_batch_add_job.

        该接口用于提交批量分配安全高级功能账号的任务。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[SubmitBatchAddJobBody]): 必填参数为 user_id_list。按 SubmitBatchAddJobBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            SubmitBatchAddJobResponse: job_id 标识已受理的任务。用 batch_add_job_result 查询处理结果。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99503
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/security/vip/submit_batch_add_job",
            json=self._checked_body(SubmitBatchAddJobBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(SubmitBatchAddJobResponse),
        )

    async def submit_batch_del_job(
        self, **fields: Unpack[SubmitBatchDelJobBody]
    ) -> SubmitBatchDelJobResponse:
        """接口英文名：submit_batch_del_job.

        该接口用于提交批量取消安全高级功能账号的任务。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[SubmitBatchDelJobBody]): 必填参数为 user_id_list。按 SubmitBatchDelJobBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            SubmitBatchDelJobResponse: job_id 标识已受理的任务。用 batch_del_job_result 查询处理结果。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99505
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/security/vip/submit_batch_del_job",
            json=self._checked_body(SubmitBatchDelJobBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(SubmitBatchDelJobResponse),
        )
