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
            **fields (Unpack[GetBody]): GetBody 定义的关键字参数。
                meeting_room_id: 必填。会议室id，协议字段 meetingroom_id。
                booking_id: 必填。会议室的预定id。

        Returns:
            GetResponse: 包含 meeting_room_id、schedule。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
