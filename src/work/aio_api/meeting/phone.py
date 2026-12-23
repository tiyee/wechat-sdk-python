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
            **fields (Unpack[CallOutBody]): CallOutBody 定义的关键字参数。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                phone_numbers: 必填。外呼的电话号码对象数组。每项须含 area、phone。

        Returns:
            CallOutResponse: 包含 phone_numbers、invalid_phone_numbers。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[GetCallOutStatusBody]): GetCallOutStatusBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
                limit: 分页大小，默认20，最大100。

        Returns:
            GetCallOutStatusResponse: 包含 phone_numbers、next_cursor、has_more。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[GetTmpOpenIdBody]): GetTmpOpenIdBody 定义的关键字参数。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                phone_numbers: 必填。外呼的电话号码对象数组，上限20个。每项须含 area、phone。

        Returns:
            GetTmpOpenIdResponse: 包含 tmp_open_id_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
