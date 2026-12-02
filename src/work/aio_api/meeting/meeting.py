# Generated from src/work/api/meeting/meeting.py by tools/generate_aio_api.py.
from typing import Optional

from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.aio_api.meeting.advanced_layout import AdvancedLayoutAPI
from wechat_sdk.work.aio_api.meeting.enroll import EnrollAPI
from wechat_sdk.work.aio_api.meeting.layout import LayoutAPI
from wechat_sdk.work.aio_api.meeting.mra import MraAPI
from wechat_sdk.work.aio_api.meeting.phone import PhoneAPI
from wechat_sdk.work.aio_api.meeting.poll import PollAPI
from wechat_sdk.work.aio_api.meeting.real_control import RealControlAPI
from wechat_sdk.work.aio_api.meeting.record.record import RecordAPI
from wechat_sdk.work.aio_api.meeting.rooms import RoomsAPI
from wechat_sdk.work.aio_api.meeting.statistics import StatisticsAPI
from wechat_sdk.work.aio_api.meeting.vip import VipAPI
from wechat_sdk.work.aio_api.meeting.waiting_room import WaitingRoomAPI
from wechat_sdk.work.aio_api.meeting.webinar.webinar import WebinarAPI
from wechat_sdk.work.models.meeting.meeting import (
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


class MeetingAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.advanced_layout = AdvancedLayoutAPI(client)
        self.enroll = EnrollAPI(client)
        self.layout = LayoutAPI(client)
        self.mra = MraAPI(client)
        self.phone = PhoneAPI(client)
        self.poll = PollAPI(client)
        self.real_control = self.realcontrol = RealControlAPI(client)
        self.record = RecordAPI(client)
        self.rooms = RoomsAPI(client)
        self.statistics = StatisticsAPI(client)
        self.vip = VipAPI(client)
        self.waiting_room = self.waitingroom = WaitingRoomAPI(client)
        self.webinar = WebinarAPI(client)

    async def cancel(self, **fields: Unpack[CancelBody]) -> StatusResponse:
        """接口英文名：cancel

        该接口用于取消预约会议。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CancelBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：check_device_in_meeting

        该接口用于获取成员设备是否入会。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CheckDeviceInMeetingBody]
        :returns: CheckDeviceInMeetingResponse 对象，保留微信返回的业务字段。
        :rtype: CheckDeviceInMeetingResponse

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
        """接口英文名：create

        该接口用于创建预约会议。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateBody]
        :returns: CreateResponse 对象，保留微信返回的业务字段。
        :rtype: CreateResponse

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
        """接口英文名：create_customer_short_url

        该接口用于创建用户专属参会链接。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateCustomerShortUrlBody]
        :returns: CreateCustomerShortUrlResponse 对象，保留微信返回的业务字段。
        :rtype: CreateCustomerShortUrlResponse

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
        """接口英文名：get_attendee_list

        该接口用于获取已参会成员列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetAttendeeListBody]
        :returns: GetAttendeeListResponse 对象，保留微信返回的业务字段。
        :rtype: GetAttendeeListResponse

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
        """接口英文名：get_customer_short_url

        该接口用于获取用户专属参会链接。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetCustomerShortUrlBody]
        :returns: GetCustomerShortUrlResponse 对象，保留微信返回的业务字段。
        :rtype: GetCustomerShortUrlResponse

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
        """接口英文名：get_guests

        该接口用于获取会议嘉宾列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetGuestsBody]
        :returns: GetGuestsResponse 对象，保留微信返回的业务字段。
        :rtype: GetGuestsResponse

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
        """接口英文名：get_info

        该接口用于获取会议详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetInfoBody]
        :returns: GetInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetInfoResponse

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
        """接口英文名：get_invitees

        该接口用于获取会议受邀成员列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetInviteesBody]
        :returns: GetInviteesResponse 对象，保留微信返回的业务字段。
        :rtype: GetInviteesResponse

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
        """接口英文名：get_quality

        该接口用于获取会议健康度。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetQualityBody]
        :returns: GetQualityResponse 对象，保留微信返回的业务字段。
        :rtype: GetQualityResponse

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
        """接口英文名：get_realtime_attendee_list

        该接口用于获取实时会中成员列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param cursort: 兼容旧版 SDK 的分页游标参数，等同于 cursor。
        :type cursort: Optional[str]
        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetRealTimeAttendeeListBody]
        :returns: GetRealTimeAttendeeListResponse 对象，保留微信返回的业务字段。
        :rtype: GetRealTimeAttendeeListResponse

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
        """接口英文名：get_user_meetingid

        该接口用于获取成员会议ID列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetUserMeetingIdBody]
        :returns: GetUserMeetingIdResponse 对象，保留微信返回的业务字段。
        :rtype: GetUserMeetingIdResponse

        https://developer.work.weixin.qq.com/document/path/99050
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/get_user_meetingid",
            json=self._checked_body(GetUserMeetingIdBody, fields),
            result_processor=response_parser(GetUserMeetingIdResponse),
        )

    async def set_guests(self, **fields: Unpack[SetGuestsBody]) -> StatusResponse:
        """接口英文名：set_guests

        该接口用于更新会议嘉宾列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetGuestsBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：set_invitees

        该接口用于更新会议受邀成员列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetInviteesBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：update

        该接口用于修改预约会议。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateBody]
        :returns: UpdateResponse 对象，保留微信返回的业务字段。
        :rtype: UpdateResponse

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
