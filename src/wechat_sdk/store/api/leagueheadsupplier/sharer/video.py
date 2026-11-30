from typing import List, Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.leagueheadsupplier.sharer.video import (
    GetFeedListRequest,
    GetFeedListResponse,
    GetFeedPromotionInfoRequest,
    GetFeedPromotionInfoResponse,
    GetShopFeedListRequest,
    GetShopFeedListResponse,
    GetShopFeedPromotionInfoRequest,
    GetShopFeedPromotionInfoResponse,
)


class VideoAPI(StoreAPI):
    @validate_request
    def getfeedlist(
        self,
        *,
        talent_appid: str,
        page_size: int,
        finder_exportusername: Optional[str] = None,
        next_key: Optional[str] = None,
    ) -> AccountResponse[GetFeedListResponse]:
        """接口英文名：getfeedlist

        该接口用于获取带货者推广的短视频信息。

        :param talent_appid: 合作的带货者id。
        :type talent_appid: str
        :param page_size: 一页获取多少个数据，最大 10。
        :type page_size: int
        :param finder_exportusername: 带货者的视频号username。
        :type finder_exportusername: Optional[str]
        :param next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        :type next_key: Optional[str]
        :returns: GetFeedListResponse 对象，包含 next_key、has_more、feed_list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetFeedListResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/video/api_getfeedlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/get_feed_list",
            json=GetFeedListRequest(
                talent_appid=talent_appid,
                finder_exportusername=finder_exportusername,
                next_key=next_key,
                page_size=page_size,
            ).to_payload(),
            result_processor=account_response_parser(GetFeedListResponse),
        )

    @validate_request
    def getfeedpromotioninfo(
        self,
        *,
        feed_list: List[JSON],
        mini_program_appid: str,
        talent_appid: str,
        sharer_appid: Optional[str] = None,
    ) -> AccountResponse[GetFeedPromotionInfoResponse]:
        """接口英文名：getfeedpromotioninfo

        该接口用于生成某个带货者的某些短视频内嵌短视频卡片需要的feedtoken。

        :param feed_list: 需要生成 token 的短视频列表信息。
            每个元素使用以下字段。

            - export_id（str，短视频 id）

        :type feed_list: List[JSON]
        :param mini_program_appid: 需要挂在的小程序 appid【需要和机构绑定】。
        :type mini_program_appid: str
        :param talent_appid: 带货者的 appid。
        :type talent_appid: str
        :param sharer_appid: 推客appid【为了生成某个推客推广的 link】。
        :type sharer_appid: Optional[str]
        :returns: GetFeedPromotionInfoResponse 对象中的 feed_list 表示推客的绑定参数列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetFeedPromotionInfoResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/video/api_getfeedpromotioninfo.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/get_feed_promotion_info",
            json=GetFeedPromotionInfoRequest(
                feed_list=feed_list,
                mini_program_appid=mini_program_appid,
                talent_appid=talent_appid,
                sharer_appid=sharer_appid,
            ).to_payload(),
            result_processor=account_response_parser(GetFeedPromotionInfoResponse),
        )

    @validate_request
    def getshopfeedlist(
        self,
        *,
        page_size: int,
        shop_appid: str,
        promoter_id: str,
        promoter_type: int,
        next_key: Optional[str] = None,
    ) -> AccountResponse[GetShopFeedListResponse]:
        """接口英文名：getshopfeedlist

        该接口用于获取小店关联账号的短视频列表。

        :param page_size: 一页获取多少个数据，最大 10。
        :type page_size: int
        :param shop_appid: 小店的 appid。
        :type shop_appid: str
        :param promoter_id: 关联账号的id，可从获取合作小店的关联账号列表中获取。
        :type promoter_id: str
        :param promoter_type: 关联账号类型【需要是视频号】。
        :type promoter_type: int
        :param next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        :type next_key: Optional[str]
        :returns: GetShopFeedListResponse 对象，包含 next_key、has_more、feed_list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetShopFeedListResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/video/api_getshopfeedlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/get_shop_feed_list",
            json=GetShopFeedListRequest(
                next_key=next_key,
                page_size=page_size,
                shop_appid=shop_appid,
                promoter_id=promoter_id,
                promoter_type=promoter_type,
            ).to_payload(),
            result_processor=account_response_parser(GetShopFeedListResponse),
        )

    @validate_request
    def getshopfeedpromotioninfo(
        self,
        *,
        shop_appid: str,
        promoter_id: str,
        mini_program_appid: str,
        feed_list: List[JSON],
        promoter_type: Optional[int] = None,
        sharer_appid: Optional[str] = None,
    ) -> AccountResponse[GetShopFeedPromotionInfoResponse]:
        """接口英文名：getshopfeedpromotioninfo

        该接口用于生成小店关联账号的短视频内嵌小程序推广信息。

        :param shop_appid: 小店的 appid。
        :type shop_appid: str
        :param promoter_id: 关联账号的id，可从获取合作小店的关联账号列表中获取。
        :type promoter_id: str
        :param mini_program_appid: 需要挂在的小程序 appid【需要和机构绑定】。
        :type mini_program_appid: str
        :param feed_list: 需要生成 token 的短视频列表信息。
            每个元素使用以下字段。

            - export_id（str，短视频 id）

        :type feed_list: List[JSON]
        :param promoter_type: 关联账号类型【需要是视频号】。
        :type promoter_type: Optional[int]
        :param sharer_appid: 推客appid【为了生成某个推客推广的 link】。
        :type sharer_appid: Optional[str]
        :returns: GetShopFeedPromotionInfoResponse 对象中的 feed_list 表示推客的绑定参数列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetShopFeedPromotionInfoResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/video/api_getshopfeedpromotioninfo.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/get_shop_feed_promotion_info",
            json=GetShopFeedPromotionInfoRequest(
                shop_appid=shop_appid,
                promoter_id=promoter_id,
                promoter_type=promoter_type,
                mini_program_appid=mini_program_appid,
                feed_list=feed_list,
                sharer_appid=sharer_appid,
            ).to_payload(),
            result_processor=account_response_parser(GetShopFeedPromotionInfoResponse),
        )
