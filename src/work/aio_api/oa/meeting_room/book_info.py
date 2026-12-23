# Generated from src/work/api/oa/meeting_room/book_info.py by tools/generate_aio_api.py.
"""企业微信会议室预订信息接口."""

from typing_extensions import Unpack

from .....core.responses import response_parser
from ....models.oa.meeting_room.book_info import GetBody, GetResponse
from ... import WorkAPI


class BookInfoAPI(WorkAPI):
    """企业微信会议室预订信息接口."""

    async def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于根据会议室预定ID查询预定详情。

        Args:
            **fields (Unpack[GetBody]): 必填参数为 meeting_room_id、booking_id。按 GetBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetResponse: 包含 meeting_room_id、schedule。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93620
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/meetingroom/bookinfo/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )


BookinfoAPI = BookInfoAPI
