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
            **fields (Unpack[ExternalUserIdToPendingIdBody]): 必填参数为 external_user_id。按 ExternalUserIdToPendingIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ExternalUserIdToPendingIdResponse: 包含 external_user_id、pending_id。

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
