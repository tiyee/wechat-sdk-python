# Generated from src/work/api/exmail/mail.py by tools/generate_aio_api.py.
"""企业微信邮箱邮件接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ...models.exmail.mail import (
    GetNewCountBody,
    GetNewCountResponse,
)
from .. import WorkAPI


class MailAPI(WorkAPI):
    """企业微信邮箱邮件接口."""

    async def get_new_count(
        self, **fields: Unpack[GetNewCountBody]
    ) -> GetNewCountResponse:
        """接口英文名：get_newcount.

        该接口用于获取邮件未读数。

        Args:
            **fields (Unpack[GetNewCountBody]): 必填参数为 user_id。按 GetNewCountBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetNewCountResponse: 包含 count。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95514
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/mail/get_newcount",
            json=self._checked_body(GetNewCountBody, fields),
            result_processor=response_parser(GetNewCountResponse),
        )

    get_newcount = get_new_count
