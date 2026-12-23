# Generated from src/work/api/id_convert/batch.py by tools/generate_aio_api.py.
"""企业微信身份标识转换批量操作接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ...models.id_convert.batch import (
    ExternalUserIdToPendingIdBody,
    ExternalUserIdToPendingIdResponse,
)
from .. import WorkAPI


class BatchAPI(WorkAPI):
    """企业微信身份标识转换批量操作接口."""

    async def external_user_id_to_pending_id(
        self, **fields: Unpack[ExternalUserIdToPendingIdBody]
    ) -> ExternalUserIdToPendingIdResponse:
        """接口英文名：external_userid_to_pending_id.

        该接口用于external_userid查询pending_id。

        仅第三方应用或代开发应用可调用。

        Args:
            **fields (Unpack[ExternalUserIdToPendingIdBody]): ExternalUserIdToPendingIdBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                external_user_id: 必填。该授权企业的外部联系人ID，协议字段 external_userid。
                chat_id: 群id，如果有传入该参数，则只检查群主是否在可见范围，同时会忽略在该群以外的external_userid。
                    如果不传入该参数，则只检查客户跟进人是否在可见范围内。

        Returns:
            ExternalUserIdToPendingIdResponse: 包含 external_user_id、pending_id。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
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
