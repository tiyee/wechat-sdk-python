# Generated from src/work/api/meeting/meeting.py by tools/generate_aio_api.py.
"""企业微信会议接口."""

from typing import Optional

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ...models.meeting.meeting import (
    CancelBody,
    CheckDeviceInMeetingBody,
    CheckDeviceInMeetingResponse,
    CreateBody,
    CreateCustomerShortUrlBody,
    CreateCustomerShortUrlResponse,
    CreateResponse,
    GetAttendeeListBody,
    GetAttendeeListResponse,
    GetCustomerShortUrlBody,
    GetCustomerShortUrlResponse,
    GetGuestsBody,
    GetGuestsResponse,
    GetInfoBody,
    GetInfoResponse,
    GetInviteesBody,
    GetInviteesResponse,
    GetQualityBody,
    GetQualityResponse,
    GetRealTimeAttendeeListBody,
    GetRealTimeAttendeeListResponse,
    GetUserMeetingIdBody,
    GetUserMeetingIdResponse,
    SetGuestsBody,
    SetInviteesBody,
    UpdateBody,
    UpdateResponse,
)
from .. import WorkAPI


class MeetingAPI(WorkAPI):
    """企业微信会议接口."""

    async def cancel(self, **fields: Unpack[CancelBody]) -> StatusResponse:
        """接口英文名：cancel.

        该接口用于取消预约会议。

        Args:
            **fields (Unpack[CancelBody]): 必填参数为 meeting_id。按 CancelBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99048
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/cancel",
            json=self._checked_body(CancelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def check_device_in_meeting(
        self, **fields: Unpack[CheckDeviceInMeetingBody]
    ) -> CheckDeviceInMeetingResponse:
        """接口英文名：check_device_in_meeting.

        该接口用于获取成员设备是否入会。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[CheckDeviceInMeetingBody]): 必填参数为 user_id、meeting_id_list。按 CheckDeviceInMeetingBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CheckDeviceInMeetingResponse: 包含 result_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98165
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/check_device_in_meeting",
            json=self._checked_body(CheckDeviceInMeetingBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(CheckDeviceInMeetingResponse),
        )

    async def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create.

        该接口用于创建预约会议。

        Args:
            **fields (Unpack[CreateBody]): 必填参数为 admin_user_id、title。按 CreateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CreateResponse: 包含 meeting_id、excess_users、meeting_code、meeting_link。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99104
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/create",
            json=self._checked_body(
                CreateBody,
                fields,
                required=("cal_id",) if self.client.role == "third-party" else (),
            ),
            result_processor=response_parser(CreateResponse),
        )

    async def create_customer_short_url(
        self, **fields: Unpack[CreateCustomerShortUrlBody]
    ) -> CreateCustomerShortUrlResponse:
        """接口英文名：create_customer_short_url.

        该接口用于创建用户专属参会链接。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[CreateCustomerShortUrlBody]): 必填参数为 meeting_id、customer_data。按 CreateCustomerShortUrlBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CreateCustomerShortUrlResponse: 包含 meeting_short_url_customer_data。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98818
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/create_customer_short_url",
            json=self._checked_body(CreateCustomerShortUrlBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(CreateCustomerShortUrlResponse),
        )

    async def get_attendee_list(
        self, **fields: Unpack[GetAttendeeListBody]
    ) -> GetAttendeeListResponse:
        """接口英文名：get_attendee_list.

        该接口用于获取已参会成员列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[GetAttendeeListBody]): 必填参数为 meeting_id。按 GetAttendeeListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetAttendeeListResponse: 包含 has_more、next_cursor、attendees。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98156
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/get_attendee_list",
            json=self._checked_body(GetAttendeeListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetAttendeeListResponse),
        )

    async def get_customer_short_url(
        self, **fields: Unpack[GetCustomerShortUrlBody]
    ) -> GetCustomerShortUrlResponse:
        """接口英文名：get_customer_short_url.

        该接口用于获取用户专属参会链接。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[GetCustomerShortUrlBody]): 必填参数为 meeting_id。按 GetCustomerShortUrlBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetCustomerShortUrlResponse: 包含 meeting_short_url_customer_data_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98819
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/get_customer_short_url",
            json=self._checked_body(GetCustomerShortUrlBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetCustomerShortUrlResponse),
        )

    async def get_guests(self, **fields: Unpack[GetGuestsBody]) -> GetGuestsResponse:
        """接口英文名：get_guests.

        该接口用于获取会议嘉宾列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[GetGuestsBody]): 必填参数为 meeting_id。按 GetGuestsBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetGuestsResponse: 包含 meeting_id、meeting_code、title、guests。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99039
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/get_guests",
            json=self._checked_body(GetGuestsBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetGuestsResponse),
        )

    async def get_info(self, **fields: Unpack[GetInfoBody]) -> GetInfoResponse:
        """接口英文名：get_info.

        该接口用于获取会议详情。

        Args:
            **fields (Unpack[GetInfoBody]): 按 GetInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetInfoResponse: 包含 admin_user_id、title、meeting_start、meeting_duration 等业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99049
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/get_info",
            json=self._checked_body(
                GetInfoBody, fields, any_of=("meeting_id", "meeting_code")
            ),
            result_processor=response_parser(GetInfoResponse),
        )

    async def get_invitees(
        self, **fields: Unpack[GetInviteesBody]
    ) -> GetInviteesResponse:
        """接口英文名：get_invitees.

        该接口用于获取会议受邀成员列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[GetInviteesBody]): 必填参数为 meeting_id。按 GetInviteesBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetInviteesResponse: 包含 has_more、next_cursor、invitees。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98160
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/get_invitees",
            json=self._checked_body(GetInviteesBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetInviteesResponse),
        )

    async def get_quality(self, **fields: Unpack[GetQualityBody]) -> GetQualityResponse:
        """接口英文名：get_quality.

        该接口用于获取会议健康度。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[GetQualityBody]): 必填参数为 meeting_id、start_time。按 GetQualityBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetQualityResponse: 包含 quality、audio_quality、video_quality、screen_share_quality 等业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98821
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/get_quality",
            json=self._checked_body(GetQualityBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetQualityResponse),
        )

    async def get_real_time_attendee_list(
        self,
        *,
        cursort: Optional[str] = None,
        **fields: Unpack[GetRealTimeAttendeeListBody],
    ) -> GetRealTimeAttendeeListResponse:
        """接口英文名：get_realtime_attendee_list.

        该接口用于获取实时会中成员列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            cursort (Optional[str]): 兼容旧版 SDK 的分页游标参数，等同于 cursor。
            **fields (Unpack[GetRealTimeAttendeeListBody]): 必填参数为 meeting_id。按 GetRealTimeAttendeeListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetRealTimeAttendeeListResponse: 包含 status、has_more、next_cursor、attendees。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98157
        """
        if cursort is not None:
            if "cursor" in fields and fields["cursor"] != cursort:
                raise ValueError("cursor and cursort must match when both are supplied")
            fields["cursor"] = cursort
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/get_realtime_attendee_list",
            json=self._checked_body(GetRealTimeAttendeeListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetRealTimeAttendeeListResponse),
        )

    async def get_user_meeting_id(
        self, **fields: Unpack[GetUserMeetingIdBody]
    ) -> GetUserMeetingIdResponse:
        """接口英文名：get_user_meetingid.

        该接口用于获取成员会议ID列表。

        Args:
            **fields (Unpack[GetUserMeetingIdBody]): 必填参数为 user_id。按 GetUserMeetingIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetUserMeetingIdResponse: 包含 next_cursor、meeting_id_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99050
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/get_user_meetingid",
            json=self._checked_body(GetUserMeetingIdBody, fields),
            result_processor=response_parser(GetUserMeetingIdResponse),
        )

    async def set_guests(self, **fields: Unpack[SetGuestsBody]) -> StatusResponse:
        """接口英文名：set_guests.

        该接口用于更新会议嘉宾列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[SetGuestsBody]): 必填参数为 meeting_id、guests。按 SetGuestsBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99040
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/set_guests",
            json=self._checked_body(SetGuestsBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    async def set_invitees(self, **fields: Unpack[SetInviteesBody]) -> StatusResponse:
        """接口英文名：set_invitees.

        该接口用于更新会议受邀成员列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[SetInviteesBody]): 必填参数为 meeting_id。按 SetInviteesBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98162
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/set_invitees",
            json=self._checked_body(SetInviteesBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> UpdateResponse:
        """接口英文名：update.

        该接口用于修改预约会议。

        Args:
            **fields (Unpack[UpdateBody]): 必填参数为 meeting_id。按 UpdateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            UpdateResponse: 包含 excess_users。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99047
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(UpdateResponse),
        )

    get_realtime_attendee_list = get_real_time_attendee_list
    get_user_meetingid = get_user_meeting_id
