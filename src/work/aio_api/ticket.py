# Generated from src/work/api/ticket.py by tools/generate_aio_api.py.
"""企业微信票据接口."""

from typing import Literal

from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ..models.query import TicketTypeParams
from ..models.ticket import GetResponse
from . import WorkAPI


class TicketAPI(WorkAPI):
    """企业微信票据接口."""

    @renamed_keywords(type="ticket_type")
    async def get(
        self, *, ticket_type: Literal["agent_config", "wx_card"]
    ) -> GetResponse:
        """接口英文名：get.

        该接口用于按类型获取应用 JS-SDK 或微信卡券签名票据。

        Args:
            ticket_type (Literal['agent_config', 'wx_card']): agent_config 用于应用 JS-SDK 签名，wx_card 用于卡券签名。

        Returns:
            GetResponse: 包含 ticket、expires_in。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90506
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/ticket/get",
            params=TicketTypeParams(ticket_type=ticket_type).to_payload(),
            result_processor=response_parser(GetResponse),
        )
