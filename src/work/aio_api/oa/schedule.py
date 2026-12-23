# Generated from src/work/api/oa/schedule.py by tools/generate_aio_api.py.
"""企业微信办公日程接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ...models.oa.schedule import (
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
from .. import WorkAPI


class ScheduleAPI(WorkAPI):
    """企业微信办公日程接口."""

    async def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add.

        该接口用于创建日程。

        Args:
            **fields (Unpack[AddBody]): 必填参数为 schedule。按 AddBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddResponse: 包含 schedule_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92622
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/schedule/add",
            json=self._checked_body(AddBody, fields),
            result_processor=response_parser(AddResponse),
        )

    async def add_attendees(self, **fields: Unpack[AddAttendeesBody]) -> StatusResponse:
        """接口英文名：add_attendees.

        该接口用于新增日程参与者。

        Args:
            **fields (Unpack[AddAttendeesBody]): 必填参数为 schedule_id。按 AddAttendeesBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97721
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/schedule/add_attendees",
            json=self._checked_body(AddAttendeesBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def del_(self, **fields: Unpack[DelBody]) -> StatusResponse:
        """接口英文名：del.

        该接口用于取消日程。

        Args:
            **fields (Unpack[DelBody]): 必填参数为 schedule_id。按 DelBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92625
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/schedule/del",
            json=self._checked_body(DelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def del_attendees(self, **fields: Unpack[DelAttendeesBody]) -> StatusResponse:
        """接口英文名：del_attendees.

        该接口用于删除日程参与者。

        Args:
            **fields (Unpack[DelAttendeesBody]): 必填参数为 schedule_id。按 DelAttendeesBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97722
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/schedule/del_attendees",
            json=self._checked_body(DelAttendeesBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取日程。

        Args:
            **fields (Unpack[GetBody]): 必填参数为 schedule_id_list。按 GetBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetResponse: 包含 schedule_list。

        Notes:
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
        """接口英文名：get_by_calendar.

        该接口用于获取日历下的日程列表。

        Args:
            **fields (Unpack[GetByCalendarBody]): 必填参数为 cal_id。按 GetByCalendarBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetByCalendarResponse: 包含 schedule_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92626
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/schedule/get_by_calendar",
            json=self._checked_body(GetByCalendarBody, fields),
            result_processor=response_parser(GetByCalendarResponse),
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> UpdateResponse:
        """接口英文名：update.

        该接口用于更新日程。

        Args:
            **fields (Unpack[UpdateBody]): 必填参数为 schedule。按 UpdateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            UpdateResponse: 包含 schedule_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92623
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/schedule/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(UpdateResponse),
        )
