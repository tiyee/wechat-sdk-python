# Generated from src/work/api/meeting/phone.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.meeting.phone import (
    CallOutBody,
    CallOutResponse,
    GetCallOutStatusBody,
    GetCallOutStatusResponse,
    GetTmpOpenIdBody,
    GetTmpOpenIdResponse,
)


class PhoneAPI(WorkAPI):
    async def call_out(self, **fields: Unpack[CallOutBody]) -> CallOutResponse:
        """接口英文名：callout

        该接口用于批量外呼。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CallOutBody]
        :returns: CallOutResponse 对象，保留微信返回的业务字段。
        :rtype: CallOutResponse

        https://developer.work.weixin.qq.com/document/path/98823
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/phone/callout",
            json=self._checked_body(CallOutBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(CallOutResponse),
        )

    async def get_call_out_status(
        self, **fields: Unpack[GetCallOutStatusBody]
    ) -> GetCallOutStatusResponse:
        """接口英文名：get_callout_status

        该接口用于获取会议的外呼状态。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetCallOutStatusBody]
        :returns: GetCallOutStatusResponse 对象，保留微信返回的业务字段。
        :rtype: GetCallOutStatusResponse

        https://developer.work.weixin.qq.com/document/path/98824
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/phone/get_callout_status",
            json=self._checked_body(GetCallOutStatusBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetCallOutStatusResponse),
        )

    async def get_tmp_open_id(
        self, **fields: Unpack[GetTmpOpenIdBody]
    ) -> GetTmpOpenIdResponse:
        """接口英文名：get_tmp_openid

        该接口用于获取电话入会的成员ID。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetTmpOpenIdBody]
        :returns: GetTmpOpenIdResponse 对象，保留微信返回的业务字段。
        :rtype: GetTmpOpenIdResponse

        https://developer.work.weixin.qq.com/document/path/98825
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/phone/get_tmp_openid",
            json=self._checked_body(GetTmpOpenIdBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetTmpOpenIdResponse),
        )

    callout = call_out
    get_callout_status = get_call_out_status
    get_tmp_openid = get_tmp_open_id
