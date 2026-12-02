# Generated from src/channels/api/live_dashboard.py by tools/generate_aio_api.py.
from wechat_sdk.channels.aio_api._api import ChannelsAPI
from wechat_sdk.channels.models.live_dashboard import (
    GetLiveDataRequest,
    GetLiveDataResponse,
    GetLiveListRequest,
    GetLiveListResponse,
)
from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser


class LiveDashboardAPI(ChannelsAPI):
    @validate_request
    async def get_live_list(self, *, ds: int) -> GetLiveListResponse:
        """接口英文名：getlivelist

        该接口用于获取直播大屏直播列表。

        :param ds: 直播日期，按 YYYYMMDD 传入，例如 20240612。
        :type ds: int
        :returns: GetLiveListResponse 对象。live_items 列出直播 ID（export_id）和创建时间，has_more 指示是否还有记录。
        :rtype: GetLiveListResponse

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
        """接口英文名：getlivedata

        该接口用于获取直播大屏数据。

        :param export_id: 直播唯一ID。
        :type export_id: str
        :returns: GetLiveDataResponse 对象，包含 trace_id、live_dashboard_data、live_comparison_index、live_ec_data_summary 等字段。
        :rtype: GetLiveDataResponse

        https://developers.weixin.qq.com/doc/channels/api/channels/livedashboard/api_getlivedata.md
        """
        return await self._arequest(
            "POST",
            "/channels/livedashboard/getlivedata",
            json=GetLiveDataRequest(export_id=export_id).to_payload(),
            result_processor=response_parser(GetLiveDataResponse),
        )
