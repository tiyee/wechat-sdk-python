# Generated from src/work/api/message.py by tools/generate_aio_api.py.
"""企业微信消息接口."""

from typing import Optional

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ..models.message import (
    RecallBody,
    SendBody,
    SendResponse,
    UpdateTemplateCardBody,
    UpdateTemplateCardResponse,
)
from ..models.query import MessageDebugParams
from . import WorkAPI


class MessageAPI(WorkAPI):
    """企业微信消息接口."""

    async def recall(self, **fields: Unpack[RecallBody]) -> StatusResponse:
        """接口英文名：recall.

        该接口用于撤回应用消息。

        Args:
            **fields (Unpack[RecallBody]): 必填参数为 msg_id。按 RecallBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94867
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/message/recall",
            json=self._checked_body(RecallBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def send(
        self, *, debug: Optional[int] = None, **fields: Unpack[SendBody]
    ) -> SendResponse:
        """接口英文名：send.

        该接口用于向指定成员、部门或标签发送应用消息。

        Args:
            debug (Optional[int]): 传 1 开启接口调试，可从错误响应获取额外的排查信息。
            **fields (Unpack[SendBody]): 消息参数使用蛇形命名，嵌套字典使用微信协议字段名。

        Returns:
            SendResponse: 包含 invalid_user、invalid_party、invalid_tag、unlicensed_user 等业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90236
        """
        message_type = fields.get("msg_type", fields.get("msgtype"))
        recipients = ("to_user", "to_party", "to_tag")
        payload = self._checked_body(
            SendBody,
            fields,
            required=(message_type,) if isinstance(message_type, str) else (),
            any_of=recipients,
        )
        return await self._arequest(
            "POST",
            "/cgi-bin/message/send",
            params=MessageDebugParams(debug=debug).to_payload(),
            json=payload,
            result_processor=response_parser(SendResponse),
        )

    async def update_template_card(
        self, **fields: Unpack[UpdateTemplateCardBody]
    ) -> UpdateTemplateCardResponse:
        """接口英文名：update_template_card.

        该接口用于更新模版卡片消息。

        Args:
            **fields (Unpack[UpdateTemplateCardBody]): 必填参数为 agent_id、response_code。按 UpdateTemplateCardBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            UpdateTemplateCardResponse: 包含 invalid_user。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94888
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/message/update_template_card",
            json=self._checked_body(
                UpdateTemplateCardBody, fields, any_of=("button", "template_card")
            ),
            result_processor=response_parser(UpdateTemplateCardResponse),
        )
