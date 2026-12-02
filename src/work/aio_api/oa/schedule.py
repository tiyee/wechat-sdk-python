# Generated from src/work/api/oa/schedule.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.oa.schedule import (
    AddAttendeesBody,
    AddBody,
    AddResponse,
    DelAttendeesBody,
    DelBody,
    GetBody,
    GetByCalendarBody,
    GetByCalendarResponse,
    GetResponse,
    UpdateBody,
    UpdateResponse,
)


class ScheduleAPI(WorkAPI):
    async def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add

        该接口用于创建日程。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddBody]
        :returns: AddResponse 对象，保留微信返回的业务字段。
        :rtype: AddResponse

        https://developer.work.weixin.qq.com/document/path/92622
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/schedule/add",
            json=self._checked_body(AddBody, fields),
            result_processor=response_parser(AddResponse),
        )

    async def add_attendees(self, **fields: Unpack[AddAttendeesBody]) -> StatusResponse:
        """接口英文名：add_attendees

        该接口用于新增日程参与者。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddAttendeesBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/97721
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/schedule/add_attendees",
            json=self._checked_body(AddAttendeesBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def del_(self, **fields: Unpack[DelBody]) -> StatusResponse:
        """接口英文名：del

        该接口用于取消日程。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DelBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92625
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/schedule/del",
            json=self._checked_body(DelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def del_attendees(self, **fields: Unpack[DelAttendeesBody]) -> StatusResponse:
        """接口英文名：del_attendees

        该接口用于删除日程参与者。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DelAttendeesBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/97722
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/schedule/del_attendees",
            json=self._checked_body(DelAttendeesBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get

        该接口用于获取日程。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetBody]
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/92624
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/schedule/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )

    async def get_by_calendar(
        self, **fields: Unpack[GetByCalendarBody]
    ) -> GetByCalendarResponse:
        """接口英文名：get_by_calendar

        该接口用于获取日历下的日程列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetByCalendarBody]
        :returns: GetByCalendarResponse 对象，保留微信返回的业务字段。
        :rtype: GetByCalendarResponse

        https://developer.work.weixin.qq.com/document/path/92626
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/schedule/get_by_calendar",
            json=self._checked_body(GetByCalendarBody, fields),
            result_processor=response_parser(GetByCalendarResponse),
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> UpdateResponse:
        """接口英文名：update

        该接口用于更新日程。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateBody]
        :returns: UpdateResponse 对象，保留微信返回的业务字段。
        :rtype: UpdateResponse

        https://developer.work.weixin.qq.com/document/path/92623
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/schedule/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(UpdateResponse),
        )
