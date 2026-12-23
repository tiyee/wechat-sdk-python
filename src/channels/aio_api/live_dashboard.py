# Generated from src/channels/api/live_dashboard.py by tools/generate_aio_api.py.
"""视频号直播看板接口."""

from ...core.request import validate_request
from ...core.responses import response_parser
from ..models.live_dashboard import (
    GetLiveDataRequest,
    GetLiveDataResponse,
    GetLiveListRequest,
    GetLiveListResponse,
)
from ._api import ChannelsAPI


class LiveDashboardAPI(ChannelsAPI):
    """视频号直播看板接口."""

    @validate_request
    async def get_live_list(self, *, ds: int) -> GetLiveListResponse:
        """接口英文名：getlivelist.

        该接口用于获取直播大屏直播列表。

        Args:
            ds (int): 直播日期，按 YYYYMMDD 传入，例如 20240612。

        Returns:
            GetLiveListResponse: live_items 列出直播 ID（export_id）和创建时间，has_more 指示是否还有记录。

        Notes:
            https://developers.weixin.qq.com/doc/channels/api/channels/livedashboard/api_getlivelist.md
        """
        return await self._arequest(
            "POST",
            "/channels/livedashboard/getlivelist",
            json=GetLiveListRequest(ds=ds).to_payload(),
            result_processor=response_parser(GetLiveListResponse),
        )

    @validate_request
    async def get_live_data(self, *, export_id: str) -> GetLiveDataResponse:
        """接口英文名：getlivedata.

        该接口用于获取直播大屏数据。

        Args:
            export_id (str): 直播唯一ID。

        Returns:
            GetLiveDataResponse: 包含 trace_id、live_dashboard_data、live_comparison_index、live_ec_data_summary 等字段。

        Notes:
            https://developers.weixin.qq.com/doc/channels/api/channels/livedashboard/api_getlivedata.md
        """
        return await self._arequest(
            "POST",
            "/channels/livedashboard/getlivedata",
            json=GetLiveDataRequest(export_id=export_id).to_payload(),
            result_processor=response_parser(GetLiveDataResponse),
        )
