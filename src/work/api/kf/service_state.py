from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.kf.service_state import (
    GetBody,
    GetResponse,
    TransBody,
    TransResponse,
)


class ServiceStateAPI(WorkAPI):
    def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get

        该接口用于获取会话状态。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[GetBody]
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/94669
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/service_state/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )

    def trans(self, **fields: Unpack[TransBody]) -> TransResponse:
        """接口英文名：trans

        该接口用于变更会话状态。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[TransBody]
        :returns: TransResponse 对象，保留微信返回的业务字段。
        :rtype: TransResponse

        https://developer.work.weixin.qq.com/document/path/94669
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/service_state/trans",
            json=self._checked_body(TransBody, fields),
            result_processor=response_parser(TransResponse),
        )
