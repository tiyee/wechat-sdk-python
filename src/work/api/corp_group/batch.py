from typing_extensions import Unpack

from ....core.responses import response_parser
from ...models.corp_group.batch import (
    ExternalUserIdToPendingIdBody,
    ExternalUserIdToPendingIdResponse,
)
from .. import WorkAPI


class BatchAPI(WorkAPI):
    def external_user_id_to_pending_id(
        self, **fields: Unpack[ExternalUserIdToPendingIdBody]
    ) -> ExternalUserIdToPendingIdResponse:
        """接口英文名：external_userid_to_pending_id

        该接口用于external_userid查询pending_id。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ExternalUserIdToPendingIdBody]
        :returns: ExternalUserIdToPendingIdResponse 对象，保留微信返回的业务字段。
        :rtype: ExternalUserIdToPendingIdResponse

        https://developer.work.weixin.qq.com/document/path/97357
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/batch/external_userid_to_pending_id",
            json=self._checked_body(ExternalUserIdToPendingIdBody, fields),
            result_processor=response_parser(ExternalUserIdToPendingIdResponse),
        )

    external_userid_to_pending_id = external_user_id_to_pending_id
