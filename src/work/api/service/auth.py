from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.service.auth import (
    Getuserdetail3rdBody,
    Getuserdetail3rdResponse,
    Getuserinfo3rdResponse,
)


class AuthAPI(WorkAPI):
    def get_user_detail_3rd(
        self, **fields: Unpack[Getuserdetail3rdBody]
    ) -> Getuserdetail3rdResponse:
        """接口英文名：getuserdetail3rd

        该接口用于获取访问用户敏感信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[Getuserdetail3rdBody]
        :returns: Getuserdetail3rdResponse 对象，保留微信返回的业务字段。
        :rtype: Getuserdetail3rdResponse

        https://developer.work.weixin.qq.com/document/path/91122
        """
        return self._request(
            "POST",
            "/cgi-bin/service/auth/getuserdetail3rd",
            json=self._checked_body(Getuserdetail3rdBody, fields),
            credential="suite",
            result_processor=response_parser(Getuserdetail3rdResponse),
        )

    def get_user_info_3rd(self, *, code: str) -> Getuserinfo3rdResponse:
        """接口英文名：getuserinfo3rd

        该接口用于获取访问用户身份。

        :type code: str
        :returns: Getuserinfo3rdResponse 对象，保留微信返回的业务字段。
        :rtype: Getuserinfo3rdResponse

        https://developer.work.weixin.qq.com/document/path/91121
        """
        return self._request(
            "GET",
            "/cgi-bin/service/auth/getuserinfo3rd",
            params={"code": code},
            credential="suite",
            allow_retry=False,
            result_processor=response_parser(Getuserinfo3rdResponse),
        )

    getuserdetail3rd = get_user_detail_3rd
    getuserinfo3rd = get_user_info_3rd
