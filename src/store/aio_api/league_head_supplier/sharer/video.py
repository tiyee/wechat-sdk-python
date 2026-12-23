# Generated from src/store/api/league_head_supplier/sharer/video.py by tools/generate_aio_api.py.
"""微信小店分享员视频接口."""

from typing import List, Optional

from .....core.request import JSON, renamed_keywords, validate_request
from .....core.responses import response_parser
from ....models.league_head_supplier.sharer.video import (
    GetFeedListRequest,
    GetFeedListResponse,
    GetFeedPromotionInfoRequest,
    GetFeedPromotionInfoResponse,
    GetShopFeedListRequest,
    GetShopFeedListResponse,
    GetShopFeedPromotionInfoRequest,
    GetShopFeedPromotionInfoResponse,
)
from ..._api import StoreAPI


class VideoAPI(StoreAPI):
    """微信小店分享员视频接口."""

    @renamed_keywords(
        talent_appid="talent_app_id", finder_exportusername="finder_export_username"
    )
    @validate_request
    async def get_feed_list(
        self,
        *,
        talent_app_id: str,
        page_size: int,
        finder_export_username: Optional[str] = None,
        next_key: Optional[str] = None,
    ) -> GetFeedListResponse:
        """接口英文名：getfeedlist.

        该接口用于获取带货者推广的短视频信息。

        Args:
            talent_app_id (str): 合作的带货者id。
            page_size (int): 一页获取多少个数据，最大 10。
            finder_export_username (Optional[str]): 带货者的视频号username。
            next_key (Optional[str]): 分页参数，第一页为空，后面返回前面一页返回的数据。

        Returns:
            GetFeedListResponse: 包含 next_key、has_more、feed_list。

        Notes:
            https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/video/api_getfeedlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_feed_list",
            json=GetFeedListRequest(
                talent_appid=talent_app_id,
                finder_exportusername=finder_export_username,
                next_key=next_key,
                page_size=page_size,
            ).to_payload(),
            result_processor=response_parser(GetFeedListResponse),
        )

    @renamed_keywords(
        mini_program_appid="mini_program_app_id",
        talent_appid="talent_app_id",
        sharer_appid="sharer_app_id",
    )
    @validate_request
    async def get_feed_promotion_info(
        self,
        *,
        feed_list: List[JSON],
        mini_program_app_id: str,
        talent_app_id: str,
        sharer_app_id: Optional[str] = None,
    ) -> GetFeedPromotionInfoResponse:
        """接口英文名：getfeedpromotioninfo.

        该接口用于生成某个带货者的某些短视频内嵌短视频卡片需要的feedtoken。

        Args:
            feed_list (List[JSON]): 需要生成 token 的短视频列表信息。
                每个元素使用以下字段。

                - export_id（str，短视频 id）
            mini_program_app_id (str): 需要挂在的小程序 appid【需要和机构绑定】。
            talent_app_id (str): 带货者的 appid。
            sharer_app_id (Optional[str]): 推客appid【为了生成某个推客推广的 link】。

        Returns:
            GetFeedPromotionInfoResponse: feed_list 表示推客的绑定参数列表。

        Notes:
            https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/video/api_getfeedpromotioninfo.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_feed_promotion_info",
            json=GetFeedPromotionInfoRequest(
                feed_list=feed_list,
                mini_program_appid=mini_program_app_id,
                talent_appid=talent_app_id,
                sharer_appid=sharer_app_id,
            ).to_payload(),
            result_processor=response_parser(GetFeedPromotionInfoResponse),
        )

    @renamed_keywords(shop_appid="shop_app_id")
    @validate_request
    async def get_shop_feed_list(
        self,
        *,
        page_size: int,
        shop_app_id: str,
        promoter_id: str,
        promoter_type: int,
        next_key: Optional[str] = None,
    ) -> GetShopFeedListResponse:
        """接口英文名：getshopfeedlist.

        该接口用于获取小店关联账号的短视频列表。

        Args:
            page_size (int): 一页获取多少个数据，最大 10。
            shop_app_id (str): 小店的 appid。
            promoter_id (str): 关联账号的id，可从获取合作小店的关联账号列表中获取。
            promoter_type (int): 关联账号类型【需要是视频号】。
            next_key (Optional[str]): 分页参数，第一页为空，后面返回前面一页返回的数据。

        Returns:
            GetShopFeedListResponse: 包含 next_key、has_more、feed_list。

        Notes:
            https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/video/api_getshopfeedlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_shop_feed_list",
            json=GetShopFeedListRequest(
                next_key=next_key,
                page_size=page_size,
                shop_appid=shop_app_id,
                promoter_id=promoter_id,
                promoter_type=promoter_type,
            ).to_payload(),
            result_processor=response_parser(GetShopFeedListResponse),
        )

    @renamed_keywords(
        shop_appid="shop_app_id",
        mini_program_appid="mini_program_app_id",
        sharer_appid="sharer_app_id",
    )
    @validate_request
    async def get_shop_feed_promotion_info(
        self,
        *,
        shop_app_id: str,
        promoter_id: str,
        mini_program_app_id: str,
        feed_list: List[JSON],
        promoter_type: Optional[int] = None,
        sharer_app_id: Optional[str] = None,
    ) -> GetShopFeedPromotionInfoResponse:
        """接口英文名：getshopfeedpromotioninfo.

        该接口用于生成小店关联账号的短视频内嵌小程序推广信息。

        Args:
            shop_app_id (str): 小店的 appid。
            promoter_id (str): 关联账号的id，可从获取合作小店的关联账号列表中获取。
            mini_program_app_id (str): 需要挂在的小程序 appid【需要和机构绑定】。
            feed_list (List[JSON]): 需要生成 token 的短视频列表信息。
                每个元素使用以下字段。

                - export_id（str，短视频 id）
            promoter_type (Optional[int]): 关联账号类型【需要是视频号】。
            sharer_app_id (Optional[str]): 推客appid【为了生成某个推客推广的 link】。

        Returns:
            GetShopFeedPromotionInfoResponse: feed_list 表示推客的绑定参数列表。

        Notes:
            https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/video/api_getshopfeedpromotioninfo.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_shop_feed_promotion_info",
            json=GetShopFeedPromotionInfoRequest(
                shop_appid=shop_app_id,
                promoter_id=promoter_id,
                promoter_type=promoter_type,
                mini_program_appid=mini_program_app_id,
                feed_list=feed_list,
                sharer_appid=sharer_app_id,
            ).to_payload(),
            result_processor=response_parser(GetShopFeedPromotionInfoResponse),
        )
