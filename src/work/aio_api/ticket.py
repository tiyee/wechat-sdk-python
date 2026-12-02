# Generated from src/work/api/ticket.py by tools/generate_aio_api.py.
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.ticket import GetResponse


class TicketAPI(WorkAPI):
    async def get(self, *, type: str) -> GetResponse:
        """接口英文名：get

        该接口用于按类型获取应用 JS-SDK 或微信卡券签名票据。

        :type type: str
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/90506
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/ticket/get",
            params={"type": type},
            result_processor=response_parser(GetResponse),
        )
