from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.meeting.phone import (
    CalloutBody,
    CalloutResponse,
    GetCalloutStatusBody,
    GetCalloutStatusResponse,
    GetTmpOpenidBody,
    GetTmpOpenidResponse,
)


class PhoneAPI(WorkAPI):
    def call_out(self, **fields: Unpack[CalloutBody]) -> CalloutResponse:
        """接口英文名：callout

        该接口用于批量外呼。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CalloutBody]
        :returns: CalloutResponse 对象，保留微信返回的业务字段。
        :rtype: CalloutResponse

        https://developer.work.weixin.qq.com/document/path/98823
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/phone/callout",
            json=self._checked_body(CalloutBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(CalloutResponse),
        )

    def get_call_out_status(
        self, **fields: Unpack[GetCalloutStatusBody]
    ) -> GetCalloutStatusResponse:
        """接口英文名：get_callout_status

        该接口用于获取会议的外呼状态。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetCalloutStatusBody]
        :returns: GetCalloutStatusResponse 对象，保留微信返回的业务字段。
        :rtype: GetCalloutStatusResponse

        https://developer.work.weixin.qq.com/document/path/98824
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/phone/get_callout_status",
            json=self._checked_body(GetCalloutStatusBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetCalloutStatusResponse),
        )

    def get_tmp_open_id(
        self, **fields: Unpack[GetTmpOpenidBody]
    ) -> GetTmpOpenidResponse:
        """接口英文名：get_tmp_openid

        该接口用于获取电话入会的成员ID。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetTmpOpenidBody]
        :returns: GetTmpOpenidResponse 对象，保留微信返回的业务字段。
        :rtype: GetTmpOpenidResponse

        https://developer.work.weixin.qq.com/document/path/98825
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/phone/get_tmp_openid",
            json=self._checked_body(GetTmpOpenidBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetTmpOpenidResponse),
        )

    callout = call_out
    get_callout_status = get_call_out_status
    get_tmp_openid = get_tmp_open_id
