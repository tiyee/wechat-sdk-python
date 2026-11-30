from wechat_sdk.channels.api._api import ChannelsAPI
from wechat_sdk.channels.models.livedashboard import (
    GetLiveDataRequest,
    GetLiveDataResponse,
    GetLiveListRequest,
    GetLiveListResponse,
)
from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)


class LiveDashboardAPI(ChannelsAPI):
    @validate_request
    def getlivelist(self, *, ds: int) -> AccountResponse[GetLiveListResponse]:
        """接口英文名：getlivelist

        该接口用于获取直播大屏直播列表。

        :param ds: 直播日期，按 YYYYMMDD 传入，例如 20240612。
        :type ds: int
        :returns: GetLiveListResponse 对象。live_items 列出直播 ID（export_id）和创建时间，has_more 指示是否还有记录。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetLiveListResponse]

        https://developers.weixin.qq.com/doc/channels/api/channels/livedashboard/api_getlivelist.md
        """
        return self._request(
            "POST",
            "/channels/livedashboard/getlivelist",
            json=GetLiveListRequest(ds=ds).to_payload(),
            result_processor=account_response_parser(GetLiveListResponse),
        )

    @validate_request
    def getlivedata(self, *, export_id: str) -> AccountResponse[GetLiveDataResponse]:
        """接口英文名：getlivedata

        该接口用于获取直播大屏数据。

        :param export_id: 直播唯一ID。
        :type export_id: str
        :returns: GetLiveDataResponse 对象，包含 trace_id、live_dashboard_data、live_comparison_index、live_ec_data_summary 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetLiveDataResponse]

        https://developers.weixin.qq.com/doc/channels/api/channels/livedashboard/api_getlivedata.md
        """
        return self._request(
            "POST",
            "/channels/livedashboard/getlivedata",
            json=GetLiveDataRequest(export_id=export_id).to_payload(),
            result_processor=account_response_parser(GetLiveDataResponse),
        )
