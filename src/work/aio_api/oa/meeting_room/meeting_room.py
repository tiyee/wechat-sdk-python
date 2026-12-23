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
            **fields (Unpack[AddBody]): 必填参数为 name、capacity。按 AddBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddResponse: 包含 meeting_room_id。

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
            **fields (Unpack[BookBody]): 必填参数为 meeting_room_id、start_time、end_time、booker。按 BookBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            BookResponse: 包含 booking_id、schedule_id。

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
            **fields (Unpack[BookByMeetingBody]): 必填参数为 meeting_room_id、meeting_id、booker。按 BookByMeetingBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            BookByMeetingResponse: 包含 booking_id、conflict_date。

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
            **fields (Unpack[BookByScheduleBody]): 必填参数为 meeting_room_id、schedule_id、booker。按 BookByScheduleBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            BookByScheduleResponse: 包含 booking_id、conflict_date。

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
            **fields (Unpack[CancelBookBody]): 必填参数为 booking_id。按 CancelBookBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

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
            **fields (Unpack[DelBody]): 必填参数为 meeting_room_id。按 DelBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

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
            **fields (Unpack[EditBody]): 必填参数为 meeting_room_id。按 EditBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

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
            **fields (Unpack[GetBookingInfoBody]): 按 GetBookingInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetBookingInfoResponse: 包含 booking_list。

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
            **fields (Unpack[ListBody]): 按 ListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListResponse: 包含 meeting_room_list。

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
