from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.auth import (
    GetTfaInfoBody,
    GetTfaInfoResponse,
    GetuserdetailBody,
    GetuserdetailResponse,
    GetuserinfoResponse,
)


class AuthAPI(WorkAPI):
    def get_tfa_info(self, **fields: Unpack[GetTfaInfoBody]) -> GetTfaInfoResponse:
        """接口英文名：get_tfa_info

        该接口用于获取用户二次验证信息。

        仅通讯录同步或自建应用可调用。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[GetTfaInfoBody]
        :returns: GetTfaInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetTfaInfoResponse

        https://developer.work.weixin.qq.com/document/path/99499
        """
        return self._request(
            "POST",
            "/cgi-bin/auth/get_tfa_info",
            json=self._checked_body(GetTfaInfoBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetTfaInfoResponse),
        )

    def getuserdetail(
        self, **fields: Unpack[GetuserdetailBody]
    ) -> GetuserdetailResponse:
        """接口英文名：getuserdetail

        该接口用于获取访问用户敏感信息。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[GetuserdetailBody]
        :returns: GetuserdetailResponse 对象，保留微信返回的业务字段。
        :rtype: GetuserdetailResponse

        https://developer.work.weixin.qq.com/document/path/95833
        """
        return self._request(
            "POST",
            "/cgi-bin/auth/getuserdetail",
            json=self._checked_body(GetuserdetailBody, fields),
            result_processor=response_parser(GetuserdetailResponse),
        )

    def getuserinfo(self, *, code: str) -> GetuserinfoResponse:
        """接口英文名：getuserinfo

        该接口用于获取访问用户身份。

        :type code: str
        :returns: GetuserinfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetuserinfoResponse

        https://developer.work.weixin.qq.com/document/path/91023
        """
        return self._request(
            "GET",
            "/cgi-bin/auth/getuserinfo",
            params={"code": code},
            allow_retry=False,
            result_processor=response_parser(GetuserinfoResponse),
        )
