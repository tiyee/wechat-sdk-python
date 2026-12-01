from typing_extensions import Unpack

from wechat_sdk.core.models import AccessTokenResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.cgi_bin import (
    GetApiDomainIpResponse,
    GetcallbackipResponse,
    GetJsapiTicketResponse,
    GetLaunchCodeBody,
    GetLaunchCodeResponse,
)


class CgiBinAPI(WorkAPI):
    def get_api_domain_ip(self) -> GetApiDomainIpResponse:
        """接口英文名：get_api_domain_ip

        该接口用于获取企业微信接口IP段。

        :returns: GetApiDomainIpResponse 对象，保留微信返回的业务字段。
        :rtype: GetApiDomainIpResponse

        https://developer.work.weixin.qq.com/document/path/92520
        """
        return self._request(
            "GET",
            "/cgi-bin/get_api_domain_ip",
            result_processor=response_parser(GetApiDomainIpResponse),
        )

    def get_js_api_ticket(self) -> GetJsapiTicketResponse:
        """接口英文名：get_jsapi_ticket

        该接口用于获取企业的 JS-SDK 签名票据。

        :returns: GetJsapiTicketResponse 对象，保留微信返回的业务字段。
        :rtype: GetJsapiTicketResponse

        https://developer.work.weixin.qq.com/document/path/90506
        """
        return self._request(
            "GET",
            "/cgi-bin/get_jsapi_ticket",
            result_processor=response_parser(GetJsapiTicketResponse),
        )

    def get_launch_code(
        self, **fields: Unpack[GetLaunchCodeBody]
    ) -> GetLaunchCodeResponse:
        """接口英文名：get_launch_code

        该接口用于打开个人聊天窗口schema。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetLaunchCodeBody]
        :returns: GetLaunchCodeResponse 对象，保留微信返回的业务字段。
        :rtype: GetLaunchCodeResponse

        https://developer.work.weixin.qq.com/document/path/94345
        """
        return self._request(
            "POST",
            "/cgi-bin/get_launch_code",
            json=self._checked_body(GetLaunchCodeBody, fields),
            result_processor=response_parser(GetLaunchCodeResponse),
        )

    def get_callback_ip(self) -> GetcallbackipResponse:
        """接口英文名：getcallbackip

        该接口用于获取企业微信回调服务器的 IP 段。

        :returns: GetcallbackipResponse 对象，保留微信返回的业务字段。
        :rtype: GetcallbackipResponse

        https://developer.work.weixin.qq.com/document/path/92521
        """
        return self._request(
            "GET",
            "/cgi-bin/getcallbackip",
            result_processor=response_parser(GetcallbackipResponse),
        )

    def get_token(self) -> AccessTokenResponse:
        """接口英文名：gettoken

        该接口用于获取当前企业应用的接口调用凭据。

        :returns: AccessTokenResponse 对象，保留微信返回的业务字段。
        :rtype: AccessTokenResponse

        https://developer.work.weixin.qq.com/document/path/91039
        """
        self.client._require_role("self-built", "customized")
        return self._request(
            "GET",
            "/cgi-bin/gettoken",
            params={
                "corpid": self.client._require_credential("app_id"),
                "corpsecret": self.client._require_credential("secret_id"),
            },
            credential=None,
            allow_retry=False,
            result_processor=response_parser(AccessTokenResponse),
        )

    get_jsapi_ticket = get_js_api_ticket
    getcallbackip = get_callback_ip
    gettoken = get_token
