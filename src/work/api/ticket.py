from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.ticket import GetResponse


class TicketAPI(WorkAPI):
    def get(self, *, type: str) -> GetResponse:
        """接口英文名：get

        该接口用于按类型获取应用 JS-SDK 或微信卡券签名票据。

        :type type: str
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/90506
        """
        return self._request(
            "GET",
            "/cgi-bin/ticket/get",
            params={"type": type},
            result_processor=response_parser(GetResponse),
        )
