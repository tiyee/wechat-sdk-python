# Generated from src/work/api/ticket.py by tools/generate_aio_api.py.
from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ..models.query import TicketTypeParams
from ..models.ticket import GetResponse
from . import WorkAPI


class TicketAPI(WorkAPI):
    @renamed_keywords(type="ticket_type")
    async def get(self, *, ticket_type: str) -> GetResponse:
        """接口英文名：get

        该接口用于按类型获取应用 JS-SDK 或微信卡券签名票据。

        :param ticket_type: agent_config 用于应用 JS-SDK 签名，wx_card 用于卡券签名。
        :type ticket_type: str
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/90506
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/ticket/get",
            params=TicketTypeParams(ticket_type=ticket_type).to_payload(),
            result_processor=response_parser(GetResponse),
        )
