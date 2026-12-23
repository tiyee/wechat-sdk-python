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
            **fields (Unpack[GetNewCountBody]): GetNewCountBody 定义的关键字参数。
                user_id: 必填。成员标识，协议字段 userid。

        Returns:
            GetNewCountResponse: 包含 count。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
