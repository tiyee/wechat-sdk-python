# Generated from src/work/api/meeting/phone.py by tools/generate_aio_api.py.
"""企业微信会议电话接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ...models.meeting.phone import (
    CallOutBody,
    CallOutResponse,
    GetCallOutStatusBody,
    GetCallOutStatusResponse,
    GetTmpOpenIdBody,
    GetTmpOpenIdResponse,
)
from .. import WorkAPI


class PhoneAPI(WorkAPI):
    """企业微信会议电话接口."""

    async def call_out(self, **fields: Unpack[CallOutBody]) -> CallOutResponse:
        """接口英文名：callout.

        该接口用于批量外呼。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[CallOutBody]): 必填参数为 meeting_id、phone_numbers。按 CallOutBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CallOutResponse: 包含 phone_numbers、invalid_phone_numbers。

        Notes:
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
        """接口英文名：get_callout_status.

        该接口用于获取会议的外呼状态。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[GetCallOutStatusBody]): 必填参数为 meeting_id。按 GetCallOutStatusBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetCallOutStatusResponse: 包含 phone_numbers、next_cursor、has_more。

        Notes:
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
        """接口英文名：get_tmp_openid.

        该接口用于获取电话入会的成员ID。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[GetTmpOpenIdBody]): 必填参数为 meeting_id、phone_numbers。按 GetTmpOpenIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetTmpOpenIdResponse: 包含 tmp_open_id_list。

        Notes:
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
