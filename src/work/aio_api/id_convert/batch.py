# Generated from src/work/api/id_convert/batch.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.id_convert.batch import (
    ExternalUserIdToPendingIdBody,
    ExternalUserIdToPendingIdResponse,
)


class BatchAPI(WorkAPI):
    async def external_user_id_to_pending_id(
        self, **fields: Unpack[ExternalUserIdToPendingIdBody]
    ) -> ExternalUserIdToPendingIdResponse:
        """接口英文名：external_userid_to_pending_id

        该接口用于external_userid查询pending_id。

        仅第三方应用或代开发应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ExternalUserIdToPendingIdBody]
        :returns: ExternalUserIdToPendingIdResponse 对象，保留微信返回的业务字段。
        :rtype: ExternalUserIdToPendingIdResponse

        https://developer.work.weixin.qq.com/document/path/95900
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/idconvert/batch/external_userid_to_pending_id",
            json=self._checked_body(ExternalUserIdToPendingIdBody, fields),
            unsupported=("self-built",),
            result_processor=response_parser(ExternalUserIdToPendingIdResponse),
        )

    external_userid_to_pending_id = external_user_id_to_pending_id
