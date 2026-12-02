# Generated from src/work/api/oa/meeting_room/meeting_room.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.aio_api.oa.meeting_room.book_info import BookInfoAPI
from wechat_sdk.work.models.oa.meeting_room.meeting_room import (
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


class MeetingRoomAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.book_info = self.bookinfo = BookInfoAPI(client)

    async def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add

        该接口用于添加会议室。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddBody]
        :returns: AddResponse 对象，保留微信返回的业务字段。
        :rtype: AddResponse

        https://developer.work.weixin.qq.com/document/path/93619
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/meetingroom/add",
            json=self._checked_body(AddBody, fields),
            result_processor=response_parser(AddResponse),
        )

    async def book(self, **fields: Unpack[BookBody]) -> BookResponse:
        """接口英文名：book

        该接口用于预定会议室。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BookBody]
        :returns: BookResponse 对象，保留微信返回的业务字段。
        :rtype: BookResponse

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
        """接口英文名：book_by_meeting

        该接口用于通过会议预定会议室。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BookByMeetingBody]
        :returns: BookByMeetingResponse 对象，保留微信返回的业务字段。
        :rtype: BookByMeetingResponse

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
        """接口英文名：book_by_schedule

        该接口用于通过日程预定会议室。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BookByScheduleBody]
        :returns: BookByScheduleResponse 对象，保留微信返回的业务字段。
        :rtype: BookByScheduleResponse

        https://developer.work.weixin.qq.com/document/path/93620
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/meetingroom/book_by_schedule",
            json=self._checked_body(BookByScheduleBody, fields),
            result_processor=response_parser(BookByScheduleResponse),
        )

    async def cancel_book(self, **fields: Unpack[CancelBookBody]) -> StatusResponse:
        """接口英文名：cancel_book

        该接口用于取消预定会议室。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CancelBookBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/93620
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/meetingroom/cancel_book",
            json=self._checked_body(CancelBookBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def del_(self, **fields: Unpack[DelBody]) -> StatusResponse:
        """接口英文名：del

        该接口用于删除会议室。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DelBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/93619
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/meetingroom/del",
            json=self._checked_body(DelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def edit(self, **fields: Unpack[EditBody]) -> StatusResponse:
        """接口英文名：edit

        该接口用于编辑会议室。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[EditBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：get_booking_info

        该接口用于查询会议室的预定信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetBookingInfoBody]
        :returns: GetBookingInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetBookingInfoResponse

        https://developer.work.weixin.qq.com/document/path/93620
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/meetingroom/get_booking_info",
            json=wire_body(GetBookingInfoBody, fields),
            result_processor=response_parser(GetBookingInfoResponse),
        )

    async def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list

        该接口用于查询会议室。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListBody]
        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/93619
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/meetingroom/list",
            json=wire_body(ListBody, fields),
            result_processor=response_parser(ListResponse),
        )


MeetingroomAPI = MeetingRoomAPI
