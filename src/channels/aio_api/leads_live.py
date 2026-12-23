# Generated from src/channels/api/leads_live.py by tools/generate_aio_api.py.
"""视频号直播线索接口."""

from typing import Optional

from ...core.models import EmptyRequest
from ...core.request import validate_request
from ...core.responses import response_parser
from ..models.leads_live import (
    GetFinderAttrByAppIDResponse,
    GetFinderLiveDataListRequest,
    GetFinderLiveDataListResponse,
    GetFinderLiveLeadsDataRequest,
    GetFinderLiveLeadsDataResponse,
)
from ._api import ChannelsAPI


class LeadsLiveAPI(ChannelsAPI):
    """视频号直播线索接口."""

    @validate_request
    async def get_finder_attr_by_app_id(self) -> GetFinderAttrByAppIDResponse:
        """接口英文名：getfinderattrbyappid.

        该接口用于获取视频号账号信息。

        Returns:
            GetFinderAttrByAppIDResponse: finder_attr 表示视频号信息。

        Notes:
            https://developers.weixin.qq.com/doc/channels/api/channels/leadslive/api_getfinderattrbyappid.md
        """
        return await self._arequest(
            "POST",
            "/channels/finderlive/get_finder_attr_by_appid",
            json=EmptyRequest().to_payload(),
            result_processor=response_parser(GetFinderAttrByAppIDResponse),
        )

    @validate_request
    async def get_finder_live_data_list(
        self,
        *,
        start_time: Optional[int] = None,
        end_time: Optional[int] = None,
        last_buffer: Optional[str] = None,
    ) -> GetFinderLiveDataListResponse:
        """接口英文名：getfinderlivedatalist.

        该接口用于获取留资直播数据详情。

        Args:
            start_time (Optional[int]): 查询范围的开始时间（与关播时间对比）。
            end_time (Optional[int]): 查询范围的结束时间（与关播时间对比）。
            last_buffer (Optional[str]): 顺序翻页，传入上次请求返回的last_buffer, 会从上次返回的结果往后翻一页。

        Returns:
            GetFinderLiveDataListResponse: 包含 last_buffer、continue_flag、item。

        Notes:
            https://developers.weixin.qq.com/doc/channels/api/channels/leadslive/api_getfinderlivedatalist.md
        """
        return await self._arequest(
            "POST",
            "/channels/finderlive/get_finder_live_data_list",
            json=GetFinderLiveDataListRequest(
                start_time=start_time, end_time=end_time, last_buffer=last_buffer
            ).to_payload(),
            result_processor=response_parser(GetFinderLiveDataListResponse),
        )

    @validate_request
    async def get_finder_live_leads_data(
        self, *, start_time: int, end_time: int, source_type: Optional[int] = None
    ) -> GetFinderLiveLeadsDataResponse:
        """接口英文名：getfinderliveleadsdata.

        该接口用于获取账号收集的留资数量。

        Args:
            start_time (int): 查询范围的开始时间（与用户留资时间对比）。
            end_time (int): 查询范围的结束时间（与用户留资时间对比）。
            source_type (Optional[int]): 留资来源类型，0 表示直播。

        Returns:
            GetFinderLiveLeadsDataResponse: item 表示留资详情。

        Notes:
            https://developers.weixin.qq.com/doc/channels/api/channels/leadslive/api_getfinderliveleadsdata.md
        """
        return await self._arequest(
            "POST",
            "/channels/finderlive/get_finder_live_leads_data",
            json=GetFinderLiveLeadsDataRequest(
                start_time=start_time, end_time=end_time, source_type=source_type
            ).to_payload(),
            result_processor=response_parser(GetFinderLiveLeadsDataResponse),
        )
