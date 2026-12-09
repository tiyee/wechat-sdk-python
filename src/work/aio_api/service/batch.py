# Generated from src/work/api/service/batch.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from ....core.request import renamed_keywords
from ....core.responses import response_parser
from ...models.query import JobIdParams
from ...models.service.batch import (
    GetResultResponse,
    UserIdToOpenUserIdBody,
    UserIdToOpenUserIdResponse,
)
from .. import WorkAPI


class BatchAPI(WorkAPI):
    @renamed_keywords(jobid="job_id")
    async def get_result(self, *, job_id: str) -> GetResultResponse:
        """接口英文名：getresult

        该接口用于获取异步任务结果。

        :param job_id: 提交任务时接口返回的任务 ID。
        :type job_id: str
        :returns: GetResultResponse 对象，保留微信返回的业务字段。
        :rtype: GetResultResponse

        https://developer.work.weixin.qq.com/document/path/91882
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/service/batch/getresult",
            params=JobIdParams(job_id=job_id).to_payload(),
            credential="provider",
            result_processor=response_parser(GetResultResponse),
        )

    async def user_id_to_open_user_id(
        self, **fields: Unpack[UserIdToOpenUserIdBody]
    ) -> UserIdToOpenUserIdResponse:
        """接口英文名：userid_to_openuserid

        该接口用于批量将成员 userid 转为服务商的 open_userid。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UserIdToOpenUserIdBody]
        :returns: UserIdToOpenUserIdResponse 对象，保留微信返回的业务字段。
        :rtype: UserIdToOpenUserIdResponse

        https://developer.work.weixin.qq.com/document/path/97062
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/batch/userid_to_openuserid",
            json=self._checked_body(UserIdToOpenUserIdBody, fields),
            credential="provider",
            result_processor=response_parser(UserIdToOpenUserIdResponse),
        )

    getresult = get_result
    userid_to_openuserid = user_id_to_open_user_id
