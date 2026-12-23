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
            **fields (Unpack[AddBody]): AddBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                schedule: 必填。日程信息。可传 schedule_id、admins、start_time 等。
                agent_id: 企业应用标识，协议字段 agentid。

        Returns:
            AddResponse: 包含 schedule_id。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[AddAttendeesBody]): AddAttendeesBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                schedule_id: 必填。日程ID。创建日程时返回的ID。
                attendees: 日程参与者列表。累计最多支持1000人。每项须含 userid。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[DelBody]): DelBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                schedule_id: 必填。日程ID。
                op_mode: 周期日程的操作范围。
                op_start_time: 本次操作开始生效的日程时间。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[DelAttendeesBody]): DelAttendeesBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                schedule_id: 必填。日程ID。创建日程时返回的ID。
                attendees: 日程参与者列表，最多可添加1000人。每项须含 userid。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[GetBody]): GetBody 定义的关键字参数。
                schedule_id_list: 必填。日程ID列表。一次最多拉取1000条。

        Returns:
            GetResponse: 包含 schedule_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[GetByCalendarBody]): GetByCalendarBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                cal_id: 必填。日历ID。
                offset: 分页，偏移量, 默认为0。
                limit: 分页，预期请求的数据量，默认为500，取值范围 1 ~ 1000。

        Returns:
            GetByCalendarResponse: 包含 schedule_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[UpdateBody]): UpdateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                schedule: 必填。日程信息。可传 schedule_id、admins、start_time 等。
                op_mode: 周期日程的操作范围。
                op_start_time: 本次操作开始生效的日程时间。
                skip_attendees: 是否保留现有参与人。

        Returns:
            UpdateResponse: 包含 schedule_id。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92623
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/schedule/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(UpdateResponse),
        )
