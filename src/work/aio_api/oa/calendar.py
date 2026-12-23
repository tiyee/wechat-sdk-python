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
            **fields (Unpack[AddBody]): 必填参数为 calendar。按 AddBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddResponse: 包含 cal_id。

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
            **fields (Unpack[DelBody]): 必填参数为 cal_id。按 DelBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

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
            **fields (Unpack[GetBody]): 必填参数为 cal_id_list。按 GetBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetResponse: 包含 calendar_list。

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
            **fields (Unpack[UpdateBody]): 必填参数为 calendar。按 UpdateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92619
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/calendar/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
