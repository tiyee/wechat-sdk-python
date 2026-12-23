# Generated from src/work/api/oa/meeting_room/meeting_room.py by tools/generate_aio_api.py.
"""企业微信办公会议室接口."""

from typing_extensions import Unpack

from .....core.models import StatusResponse
from .....core.responses import response_parser
from ...._field_names import wire_body
from ....models.oa.meeting_room.meeting_room import (
    AddBody,
    AddResponse,
    BookBody,
    BookByMeetingBody,
    BookByMeetingResponse,
    BookByScheduleBody,
    BookByScheduleResponse,
    BookResponse,
    CancelBookBody,
    DelBody,
    EditBody,
    GetBookingInfoBody,
    GetBookingInfoResponse,
    ListBody,
    ListResponse,
)
from ... import WorkAPI


class MeetingRoomAPI(WorkAPI):
    """企业微信办公会议室接口."""

    async def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add.

        该接口用于添加会议室。

        Args:
            **fields (Unpack[AddBody]): AddBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                name: 必填。会议室名称，最多30个字符。
                capacity: 必填。会议室所能容纳的人数。
                city: 会议室所在城市。
                building: 会议室所在楼宇。
                floor: 会议室所在楼层。
                equipment: 会议室设备的类型编号列表。
                coordinate: 会议室地理坐标。可传 latitude、longitude。
                range: 业务规则适用的成员或部门范围。可传 user_list、department_list。

        Returns:
            AddResponse: 包含 meeting_room_id。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93619
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/meetingroom/add",
            json=self._checked_body(AddBody, fields),
            result_processor=response_parser(AddResponse),
        )

    async def book(self, **fields: Unpack[BookBody]) -> BookResponse:
        """接口英文名：book.

        该接口用于预定会议室。

        Args:
            **fields (Unpack[BookBody]): BookBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_room_id: 必填。会议室id，协议字段 meetingroom_id。
                start_time: 必填。查询预定的起始时间，默认为当前时间。
                end_time: 必填。查询预定的结束时间， 默认为明日0时。
                booker: 必填。预定人的userid。
                subject: 会议主题。
                attendees: 参与人的userid列表。

        Returns:
            BookResponse: 包含 booking_id、schedule_id。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93620
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/meetingroom/book",
            json=self._checked_body(BookBody, fields),
            result_processor=response_parser(BookResponse),
        )

    async def book_by_meeting(
        self, **fields: Unpack[BookByMeetingBody]
    ) -> BookByMeetingResponse:
        """接口英文名：book_by_meeting.

        该接口用于通过会议预定会议室。

        Args:
            **fields (Unpack[BookByMeetingBody]): BookByMeetingBody 定义的关键字参数。
                meeting_room_id: 必填。会议室id，协议字段 meetingroom_id。
                meeting_id: 必填。会议id，仅可使用同应用创建的会议，协议字段 meetingid。
                booker: 必填。预定人的userid。

        Returns:
            BookByMeetingResponse: 包含 booking_id、conflict_date。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93620
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/meetingroom/book_by_meeting",
            json=self._checked_body(BookByMeetingBody, fields),
            result_processor=response_parser(BookByMeetingResponse),
        )

    async def book_by_schedule(
        self, **fields: Unpack[BookByScheduleBody]
    ) -> BookByScheduleResponse:
        """接口英文名：book_by_schedule.

        该接口用于通过日程预定会议室。

        Args:
            **fields (Unpack[BookByScheduleBody]): BookByScheduleBody 定义的关键字参数。
                meeting_room_id: 必填。会议室id，协议字段 meetingroom_id。
                schedule_id: 必填。会议关联日程的id。
                booker: 必填。预定人的userid。

        Returns:
            BookByScheduleResponse: 包含 booking_id、conflict_date。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93620
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/meetingroom/book_by_schedule",
            json=self._checked_body(BookByScheduleBody, fields),
            result_processor=response_parser(BookByScheduleResponse),
        )

    async def cancel_book(self, **fields: Unpack[CancelBookBody]) -> StatusResponse:
        """接口英文名：cancel_book.

        该接口用于取消预定会议室。

        Args:
            **fields (Unpack[CancelBookBody]): CancelBookBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                booking_id: 必填。会议室的预定id。
                keep_schedule: 是否保留日程，0-同步删除 1-保留，仅对非重复日程有效。
                cancel_date: 对于重复日程，如果不填写此参数，表示取消所有重复预定；如果填写，则表示取消对应日期当天的会议室预定。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93620
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/meetingroom/cancel_book",
            json=self._checked_body(CancelBookBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def del_(self, **fields: Unpack[DelBody]) -> StatusResponse:
        """接口英文名：del.

        该接口用于删除会议室。

        Args:
            **fields (Unpack[DelBody]): DelBody 定义的关键字参数。
                meeting_room_id: 必填。会议室的id，协议字段 meetingroom_id。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93619
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/meetingroom/del",
            json=self._checked_body(DelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def edit(self, **fields: Unpack[EditBody]) -> StatusResponse:
        """接口英文名：edit.

        该接口用于编辑会议室。

        Args:
            **fields (Unpack[EditBody]): EditBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_room_id: 必填。会议室的id，协议字段 meetingroom_id。
                name: 会议室名称，最多30个字符。
                capacity: 会议室所能容纳的人数。
                city: 会议室所在城市。
                building: 会议室所在楼宇。
                floor: 会议室所在楼层。
                equipment: 会议室设备的类型编号列表。
                coordinate: 会议室地理坐标。可传 latitude、longitude。
                range: 业务规则适用的成员或部门范围。可传 user_list、department_list。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93619
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/meetingroom/edit",
            json=self._checked_body(EditBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get_booking_info(
        self, **fields: Unpack[GetBookingInfoBody]
    ) -> GetBookingInfoResponse:
        """接口英文名：get_booking_info.

        该接口用于查询会议室的预定信息。

        Args:
            **fields (Unpack[GetBookingInfoBody]): GetBookingInfoBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_room_id: 会议室id，协议字段 meetingroom_id。
                start_time: 查询预定的起始时间，默认为当前时间。
                end_time: 查询预定的结束时间， 默认为明日0时。
                city: 会议室所在城市。
                building: 会议室所在楼宇。
                floor: 会议室所在楼层。

        Returns:
            GetBookingInfoResponse: 包含 booking_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93620
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/meetingroom/get_booking_info",
            json=wire_body(GetBookingInfoBody, fields),
            result_processor=response_parser(GetBookingInfoResponse),
        )

    async def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于查询会议室。

        Args:
            **fields (Unpack[ListBody]): ListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                city: 会议室所在城市。
                building: 会议室所在楼宇。
                floor: 会议室所在楼层。
                equipment: 会议室设备的类型编号列表。

        Returns:
            ListResponse: 包含 meeting_room_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93619
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/meetingroom/list",
            json=wire_body(ListBody, fields),
            result_processor=response_parser(ListResponse),
        )


MeetingroomAPI = MeetingRoomAPI
