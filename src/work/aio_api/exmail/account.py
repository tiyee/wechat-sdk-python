# Generated from src/work/api/exmail/account.py by tools/generate_aio_api.py.
"""企业微信邮箱账号接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ...models.exmail.account import ActEmailBody
from .. import WorkAPI


class AccountAPI(WorkAPI):
    """企业微信邮箱账号接口."""

    async def act_email(self, **fields: Unpack[ActEmailBody]) -> StatusResponse:
        """接口英文名：act_email.

        该接口用于禁用/启用邮箱账号。

        Args:
            **fields (Unpack[ActEmailBody]): 必填参数为 type。按 ActEmailBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95512
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/account/act_email",
            json=self._checked_body(
                ActEmailBody, fields, any_of=("user_id", "public_email_id")
            ),
            result_processor=response_parser(StatusResponse),
        )
