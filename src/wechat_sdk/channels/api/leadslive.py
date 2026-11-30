from typing import Optional

from wechat_sdk.channels.api._api import ChannelsAPI
from wechat_sdk.channels.models.leadslive import (
    GetFinderAttrByAppIDResponse,
    GetFinderLiveDataListRequest,
    GetFinderLiveDataListResponse,
    GetFinderLiveLeadsDataRequest,
    GetFinderLiveLeadsDataResponse,
)
from wechat_sdk.core.models import EmptyRequest
from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)


class LeadsLiveAPI(ChannelsAPI):
    @validate_request
    def getfinderattrbyappid(self) -> AccountResponse[GetFinderAttrByAppIDResponse]:
        """接口英文名：getfinderattrbyappid

        该接口用于获取视频号账号信息。

        :returns: GetFinderAttrByAppIDResponse 对象中的 finder_attr 表示视频号信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetFinderAttrByAppIDResponse]

        https://developers.weixin.qq.com/doc/channels/api/channels/leadslive/api_getfinderattrbyappid.md
        """
        return self._request(
            "POST",
            "/channels/finderlive/get_finder_attr_by_appid",
            json=EmptyRequest().to_payload(),
            result_processor=account_response_parser(GetFinderAttrByAppIDResponse),
        )

    @validate_request
    def getfinderlivedatalist(
        self,
        *,
        start_time: Optional[int] = None,
        end_time: Optional[int] = None,
        last_buffer: Optional[str] = None,
    ) -> AccountResponse[GetFinderLiveDataListResponse]:
        """接口英文名：getfinderlivedatalist

        该接口用于获取留资直播数据详情。

        :param start_time: 查询范围的开始时间（与关播时间对比）。
        :type start_time: Optional[int]
        :param end_time: 查询范围的结束时间（与关播时间对比）。
        :type end_time: Optional[int]
        :param last_buffer: 顺序翻页，传入上次请求返回的last_buffer, 会从上次返回的结果往后翻一页。
        :type last_buffer: Optional[str]
        :returns: GetFinderLiveDataListResponse 对象，包含 last_buffer、continue_flag、item。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetFinderLiveDataListResponse]

        https://developers.weixin.qq.com/doc/channels/api/channels/leadslive/api_getfinderlivedatalist.md
        """
        return self._request(
            "POST",
            "/channels/finderlive/get_finder_live_data_list",
            json=GetFinderLiveDataListRequest(
                start_time=start_time, end_time=end_time, last_buffer=last_buffer
            ).to_payload(),
            result_processor=account_response_parser(GetFinderLiveDataListResponse),
        )

    @validate_request
    def getfinderliveleadsdata(
        self, *, start_time: int, end_time: int, source_type: Optional[int] = None
    ) -> AccountResponse[GetFinderLiveLeadsDataResponse]:
        """接口英文名：getfinderliveleadsdata

        该接口用于获取账号收集的留资数量。

        :param start_time: 查询范围的开始时间（与用户留资时间对比）。
        :type start_time: int
        :param end_time: 查询范围的结束时间（与用户留资时间对比）。
        :type end_time: int
        :param source_type: 来源类型，枚举值详情请参考下文。
        :type source_type: Optional[int]
        :returns: GetFinderLiveLeadsDataResponse 对象中的 item 表示留资详情。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetFinderLiveLeadsDataResponse]

        https://developers.weixin.qq.com/doc/channels/api/channels/leadslive/api_getfinderliveleadsdata.md
        """
        return self._request(
            "POST",
            "/channels/finderlive/get_finder_live_leads_data",
            json=GetFinderLiveLeadsDataRequest(
                start_time=start_time, end_time=end_time, source_type=source_type
            ).to_payload(),
            result_processor=account_response_parser(GetFinderLiveLeadsDataResponse),
        )
