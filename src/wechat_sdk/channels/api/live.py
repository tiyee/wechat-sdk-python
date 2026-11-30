from wechat_sdk.channels.api._api import ChannelsAPI
from wechat_sdk.channels.models.live import (
    GetFinderLiveNoticeRecordListResponse,
    GetFinderLiveRecordListResponse,
)
from wechat_sdk.core.models import EmptyRequest
from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)


class LiveAPI(ChannelsAPI):
    @validate_request
    def getfinderliverecordlist(
        self,
    ) -> AccountResponse[GetFinderLiveRecordListResponse]:
        """接口英文名：getfinderliverecordlist

        该接口用于查询当前视频号的直播记录。

        :returns: 包含 live_list 的 GetFinderLiveRecordListResponse 对象。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetFinderLiveRecordListResponse]

        https://developers.weixin.qq.com/doc/channels/api/channels/live/api_getfinderliverecordlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/finderlive/getfinderliverecordlist",
            json=EmptyRequest().to_payload(),
            result_processor=account_response_parser(GetFinderLiveRecordListResponse),
        )

    @validate_request
    def getfinderlivenoticerecordlist(
        self,
    ) -> AccountResponse[GetFinderLiveNoticeRecordListResponse]:
        """接口英文名：getfinderlivenoticerecordlist

        该接口用于查询当前视频号的直播预约记录。

        :returns: 包含 live_notice_list 的 GetFinderLiveNoticeRecordListResponse 对象。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetFinderLiveNoticeRecordListResponse]

        https://developers.weixin.qq.com/doc/channels/api/channels/live/api_getfinderlivenoticerecordlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/finderlive/getfinderlivenoticerecordlist",
            json=EmptyRequest().to_payload(),
            result_processor=account_response_parser(
                GetFinderLiveNoticeRecordListResponse
            ),
        )
