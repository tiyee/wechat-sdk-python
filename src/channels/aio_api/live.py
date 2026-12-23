# Generated from src/channels/api/live.py by tools/generate_aio_api.py.
"""视频号直播接口."""

from ...core.models import EmptyRequest
from ...core.request import validate_request
from ...core.responses import response_parser
from ..models.live import (
    GetFinderLiveNoticeRecordListResponse,
    GetFinderLiveRecordListResponse,
)
from ._api import ChannelsAPI


class LiveAPI(ChannelsAPI):
    """视频号直播接口."""

    @validate_request
    async def get_finder_live_record_list(
        self,
    ) -> GetFinderLiveRecordListResponse:
        """接口英文名：getfinderliverecordlist.

        该接口用于查询当前视频号的直播记录。

        Returns:
            GetFinderLiveRecordListResponse: 包含 live_list 的 GetFinderLiveRecordListResponse 对象。

        Notes:
            https://developers.weixin.qq.com/doc/channels/api/channels/live/api_getfinderliverecordlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/finderlive/getfinderliverecordlist",
            json=EmptyRequest().to_payload(),
            result_processor=response_parser(GetFinderLiveRecordListResponse),
        )

    @validate_request
    async def get_finder_live_notice_record_list(
        self,
    ) -> GetFinderLiveNoticeRecordListResponse:
        """接口英文名：getfinderlivenoticerecordlist.

        该接口用于查询当前视频号的直播预约记录。

        Returns:
            GetFinderLiveNoticeRecordListResponse: 包含 live_notice_list 的 GetFinderLiveNoticeRecordListResponse 对象。

        Notes:
            https://developers.weixin.qq.com/doc/channels/api/channels/live/api_getfinderlivenoticerecordlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/finderlive/getfinderlivenoticerecordlist",
            json=EmptyRequest().to_payload(),
            result_processor=response_parser(GetFinderLiveNoticeRecordListResponse),
        )
