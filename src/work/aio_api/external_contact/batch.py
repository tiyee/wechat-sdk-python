# Generated from src/work/api/external_contact/batch.py by tools/generate_aio_api.py.
"""企业微信客户联系批量操作接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ...models.external_contact.batch import (
    GetByUserBody,
    GetByUserResponse,
)
from .. import WorkAPI


class BatchAPI(WorkAPI):
    """企业微信客户联系批量操作接口."""

    async def get_by_user(self, **fields: Unpack[GetByUserBody]) -> GetByUserResponse:
        """接口英文名：get_by_user.

        该接口用于批量获取客户详情。

        Args:
            **fields (Unpack[GetByUserBody]): 必填参数为 user_id_list。按 GetByUserBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetByUserResponse: 包含 external_contact_list、next_cursor、fail_info。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92994
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/batch/get_by_user",
            json=self._checked_body(GetByUserBody, fields),
            result_processor=response_parser(GetByUserResponse),
        )
