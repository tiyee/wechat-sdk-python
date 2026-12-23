# Generated from src/work/api/external_contact/message.py by tools/generate_aio_api.py.
"""企业微信客户联系消息接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ...models.external_contact.message import (
    SendBody,
    SendResponse,
)
from .. import WorkAPI


class MessageAPI(WorkAPI):
    """企业微信客户联系消息接口."""

    async def send(self, **fields: Unpack[SendBody]) -> SendResponse:
        """接口英文名：send.

        该接口用于发送「学校通知」。

        Args:
            **fields (Unpack[SendBody]): 消息参数使用蛇形命名，嵌套字典使用微信协议字段名。

        Returns:
            SendResponse: 包含 invalid_parent_user_id、invalid_student_user_id、invalid_party。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91609
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/message/send",
            json=self._checked_body(SendBody, fields),
            result_processor=response_parser(SendResponse),
        )
