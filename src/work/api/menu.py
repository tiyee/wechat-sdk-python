from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.menu import CreateBody


class MenuAPI(WorkAPI):
    def create(self, *, agentid: int, **fields: Unpack[CreateBody]) -> StatusResponse:
        """接口英文名：create

        该接口用于创建菜单。

        :type agentid: int
        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[CreateBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90231
        """
        return self._request(
            "POST",
            "/cgi-bin/menu/create",
            params={"agentid": agentid},
            json=self._checked_body(CreateBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def delete(self, *, agentid: int) -> StatusResponse:
        """接口英文名：delete

        该接口用于删除菜单。

        :type agentid: int
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90233
        """
        return self._request(
            "GET",
            "/cgi-bin/menu/delete",
            params={"agentid": agentid},
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    def get(self, *, agentid: int) -> StatusResponse:
        """接口英文名：get

        该接口用于获取菜单。

        :type agentid: int
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90232
        """
        return self._request(
            "GET",
            "/cgi-bin/menu/get",
            params={"agentid": agentid},
            result_processor=response_parser(StatusResponse),
        )
