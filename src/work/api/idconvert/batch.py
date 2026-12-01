from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.idconvert.batch import (
    ExternalUseridToPendingIdBody,
    ExternalUseridToPendingIdResponse,
)


class BatchAPI(WorkAPI):
    def external_userid_to_pending_id(
        self, **fields: Unpack[ExternalUseridToPendingIdBody]
    ) -> ExternalUseridToPendingIdResponse:
        """接口英文名：external_userid_to_pending_id

        该接口用于external_userid查询pending_id。

        仅第三方应用或代开发应用可调用。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[ExternalUseridToPendingIdBody]
        :returns: ExternalUseridToPendingIdResponse 对象，保留微信返回的业务字段。
        :rtype: ExternalUseridToPendingIdResponse

        https://developer.work.weixin.qq.com/document/path/95900
        """
        return self._request(
            "POST",
            "/cgi-bin/idconvert/batch/external_userid_to_pending_id",
            json=self._checked_body(ExternalUseridToPendingIdBody, fields),
            unsupported=("self-built",),
            result_processor=response_parser(ExternalUseridToPendingIdResponse),
        )
