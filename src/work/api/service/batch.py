from typing_extensions import Unpack

from wechat_sdk.core.request import renamed_keywords
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.service.batch import (
    GetresultResponse,
    UseridToOpenuseridBody,
    UseridToOpenuseridResponse,
)


class BatchAPI(WorkAPI):
    @renamed_keywords(jobid="job_id")
    def get_result(self, *, job_id: str) -> GetresultResponse:
        """接口英文名：getresult

        该接口用于获取异步任务结果。

        :type job_id: str
        :returns: GetresultResponse 对象，保留微信返回的业务字段。
        :rtype: GetresultResponse

        https://developer.work.weixin.qq.com/document/path/91882
        """
        return self._request(
            "GET",
            "/cgi-bin/service/batch/getresult",
            params={"jobid": job_id},
            credential="provider",
            result_processor=response_parser(GetresultResponse),
        )

    def user_id_to_open_user_id(
        self, **fields: Unpack[UseridToOpenuseridBody]
    ) -> UseridToOpenuseridResponse:
        """接口英文名：userid_to_openuserid

        该接口用于批量将成员 userid 转为服务商的 open_userid。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UseridToOpenuseridBody]
        :returns: UseridToOpenuseridResponse 对象，保留微信返回的业务字段。
        :rtype: UseridToOpenuseridResponse

        https://developer.work.weixin.qq.com/document/path/97062
        """
        return self._request(
            "POST",
            "/cgi-bin/service/batch/userid_to_openuserid",
            json=self._checked_body(UseridToOpenuseridBody, fields),
            credential="provider",
            result_processor=response_parser(UseridToOpenuseridResponse),
        )

    getresult = get_result
    userid_to_openuserid = user_id_to_open_user_id
