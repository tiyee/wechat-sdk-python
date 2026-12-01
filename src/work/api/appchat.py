from typing_extensions import Unpack

from wechat_sdk.core.models import JSONValue, StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.appchat import (
    CreateBody,
    CreateResponse,
    GetResponse,
    UpdateBody,
)


class AppchatAPI(WorkAPI):
    def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create

        该接口用于创建群聊会话。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[CreateBody]
        :returns: CreateResponse 对象，保留微信返回的业务字段。
        :rtype: CreateResponse

        https://developer.work.weixin.qq.com/document/path/90245
        """
        return self._request(
            "POST",
            "/cgi-bin/appchat/create",
            json=self._checked_body(CreateBody, fields),
            result_processor=response_parser(CreateResponse),
        )

    def get(self, *, chatid: str) -> GetResponse:
        """接口英文名：get

        该接口用于获取群聊会话。

        :type chatid: str
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/98914
        """
        return self._request(
            "GET",
            "/cgi-bin/appchat/get",
            params={"chatid": chatid},
            result_processor=response_parser(GetResponse),
        )

    def send(self, **fields: JSONValue) -> StatusResponse:
        """接口英文名：send

        该接口用于应用推送消息。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90248
        """
        return self._request(
            "POST",
            "/cgi-bin/appchat/send",
            json=fields,
            result_processor=response_parser(StatusResponse),
        )

    def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update

        该接口用于修改群聊会话。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[UpdateBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98913
        """
        return self._request(
            "POST",
            "/cgi-bin/appchat/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
