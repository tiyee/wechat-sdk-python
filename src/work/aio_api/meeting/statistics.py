# Generated from src/work/api/meeting/statistics.py by tools/generate_aio_api.py.
"""企业微信会议统计接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ...models.meeting.statistics import (
    GetStartListBody,
    GetStartListResponse,
)
from .. import WorkAPI


class StatisticsAPI(WorkAPI):
    """企业微信会议统计接口."""

    async def get_start_list(
        self, **fields: Unpack[GetStartListBody]
    ) -> GetStartListResponse:
        """接口英文名：get_start_list.

        该接口用于获取会议发起记录。

        Args:
            **fields (Unpack[GetStartListBody]): 必填参数为 type、begin_time、end_time。按 GetStartListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetStartListResponse: 包含 next_cursor、meeting_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99651
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/statistics/get_start_list",
            json=self._checked_body(GetStartListBody, fields),
            result_processor=response_parser(GetStartListResponse),
        )
