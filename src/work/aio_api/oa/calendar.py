# Generated from src/work/api/oa/calendar.py by tools/generate_aio_api.py.
"""企业微信办公日历接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ...models.oa.calendar import (
    AddBody,
    AddResponse,
    DelBody,
    GetBody,
    GetResponse,
    UpdateBody,
)
from .. import WorkAPI


class CalendarAPI(WorkAPI):
    """企业微信办公日历接口."""

    async def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add.

        该接口用于创建日历。

        Args:
            **fields (Unpack[AddBody]): AddBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                calendar: 必填。日历信息。可传 cal_id、admins、set_as_default 等。
                agent_id: 企业应用标识，协议字段 agentid。

        Returns:
            AddResponse: 包含 cal_id。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92618
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/calendar/add",
            json=self._checked_body(AddBody, fields),
            result_processor=response_parser(AddResponse),
        )

    async def del_(self, **fields: Unpack[DelBody]) -> StatusResponse:
        """接口英文名：del.

        该接口用于删除日历。

        Args:
            **fields (Unpack[DelBody]): DelBody 定义的关键字参数。
                cal_id: 必填。日历ID。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92620
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/calendar/del",
            json=self._checked_body(DelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取日历。

        Args:
            **fields (Unpack[GetBody]): GetBody 定义的关键字参数。
                cal_id_list: 必填。日历ID列表，调用创建日历接口后获得。一次最多可获取1000条。

        Returns:
            GetResponse: 包含 calendar_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92621
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/calendar/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于更新日历。

        Args:
            **fields (Unpack[UpdateBody]): UpdateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                calendar: 必填。日历信息。可传 cal_id、admins、set_as_default 等。
                skip_public_range: 是否保留现有日历公开范围。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92619
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/calendar/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
