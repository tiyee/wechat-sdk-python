# Generated from src/store/api/league_head_supplier/sharer/live.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.store.aio_api._api import StoreAPI
from wechat_sdk.store.models.league_head_supplier.sharer.live import (
    GetLiveCommissionProductListRequest,
    GetLiveCommissionProductListResponse,
    GetLiveNoticePromoterShareLinkRequest,
    GetLiveNoticePromoterShareLinkResponse,
    GetLiveNoticeRecordListRequest,
    GetLiveNoticeRecordListResponse,
    GetLiveNoticeRecordQrCodeRequest,
    GetLiveNoticeRecordQrCodeResponse,
    GetLiveNoticeReservationInfoRequest,
    GetLiveNoticeReservationInfoResponse,
    GetLiveNoticeStatsRequest,
    GetLiveNoticeStatsResponse,
    GetLiveProtectionQrCodeResponse,
    GetLiveRecordListRequest,
    GetLiveRecordListResponse,
    GetLiveRecordQrCodeRequest,
    GetLiveRecordQrCodeResponse,
    GetPromoterLiveStatsRequest,
    GetPromoterLiveStatsResponse,
    GetShopLiveCommissionProductListRequest,
    GetShopLiveCommissionProductListResponse,
    GetShopLiveNoticePromoterShareLinkRequest,
    GetShopLiveNoticePromoterShareLinkResponse,
    GetShopLiveNoticeRecordListRequest,
    GetShopLiveNoticeRecordListResponse,
    GetShopLiveNoticeRecordQrCodeRequest,
    GetShopLiveNoticeRecordQrCodeResponse,
    GetShopLiveRecordListRequest,
    GetShopLiveRecordListResponse,
    GetShopLiveRecordQrCodeRequest,
    GetShopLiveRecordQrCodeResponse,
)


class LiveAPI(StoreAPI):
    @validate_request
    async def get_live_protection_qr_code(
        self,
    ) -> GetLiveProtectionQrCodeResponse:
        """接口英文名：getliveprotectionqrcode

        该接口用于获取直播大场保护的提报二维码。

        :returns: GetLiveProtectionQrCodeResponse 对象中的 qr_code_url 表示二维码的 url。
        :rtype: GetLiveProtectionQrCodeResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getliveprotectionqrcode.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/liveprotection/getqrcode",
            result_processor=response_parser(GetLiveProtectionQrCodeResponse),
        )

    @renamed_keywords(talent_appid="talent_app_id")
    @validate_request
    async def get_live_commission_product_list(
        self, *, talent_app_id: str, page_size: int, next_key: Optional[str] = None
    ) -> GetLiveCommissionProductListResponse:
        """接口英文名：getlivecommissionproductlist

        该接口用于获取某个带货者当前直播的带货商品列表。

        :param talent_app_id: 带货者的 appid。
        :type talent_app_id: str
        :param page_size: 一页获取多少个商品，最大 10。
        :type page_size: int
        :param next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        :type next_key: Optional[str]
        :returns: GetLiveCommissionProductListResponse 对象，包含 next_key、has_more、product_list。
        :rtype: GetLiveCommissionProductListResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getlivecommissionproductlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_live_commission_product_list",
            json=GetLiveCommissionProductListRequest(
                talent_appid=talent_app_id, next_key=next_key, page_size=page_size
            ).to_payload(),
            result_processor=response_parser(GetLiveCommissionProductListResponse),
        )

    @renamed_keywords(talent_appid="talent_app_id")
    @validate_request
    async def get_live_notice_record_list(
        self, *, talent_app_id: str
    ) -> GetLiveNoticeRecordListResponse:
        """接口英文名：getlivenoticerecordlist

        该接口用于获取带货者的直播预约列表。

        :param talent_app_id: 带货者的 appid。
        :type talent_app_id: str
        :returns: GetLiveNoticeRecordListResponse 对象中的 live_notice_record_list 表示直播预约数据。
        :rtype: GetLiveNoticeRecordListResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getlivenoticerecordlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_live_notice_record_list",
            json=GetLiveNoticeRecordListRequest(
                talent_appid=talent_app_id
            ).to_payload(),
            result_processor=response_parser(GetLiveNoticeRecordListResponse),
        )

    @renamed_keywords(talent_appid="talent_app_id", sharer_appid="sharer_app_id")
    @validate_request
    async def get_live_notice_record_qr_code(
        self, *, talent_app_id: str, notice_id: str, sharer_app_id: str
    ) -> GetLiveNoticeRecordQrCodeResponse:
        """接口英文名：getlivenoticerecordqrcode

        该接口用于为某个推客生成单个直播预约的推广二维码。

        :param talent_app_id: 带货者的 appid。
        :type talent_app_id: str
        :param notice_id: 直播预约 id。
        :type notice_id: str
        :param sharer_app_id: 推客的 appid。
        :type sharer_app_id: str
        :returns: GetLiveNoticeRecordQrCodeResponse 对象中的 qr_code_url 表示二维码的 url。
        :rtype: GetLiveNoticeRecordQrCodeResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getlivenoticerecordqrcode.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_live_notice_record_qr_code",
            json=GetLiveNoticeRecordQrCodeRequest(
                talent_appid=talent_app_id,
                notice_id=notice_id,
                sharer_appid=sharer_app_id,
            ).to_payload(),
            result_processor=response_parser(GetLiveNoticeRecordQrCodeResponse),
        )

    @renamed_keywords(sharer_appid="sharer_app_id")
    @validate_request
    async def get_live_notice_reservation_info(
        self, *, live_notice_id: str, sharer_app_id: str
    ) -> GetLiveNoticeReservationInfoResponse:
        """接口英文名：getlivenoticereservationinfo

        该接口用于获取直播预约的单个推客的推广预约人数。

        :param live_notice_id: 直播预约id。
        :type live_notice_id: str
        :param sharer_app_id: 推客 appid。
        :type sharer_app_id: str
        :returns: GetLiveNoticeReservationInfoResponse 对象中的 count 表示预约人数。
        :rtype: GetLiveNoticeReservationInfoResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getlivenoticereservationinfo.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_live_notice_reservation_info",
            json=GetLiveNoticeReservationInfoRequest(
                live_notice_id=live_notice_id, sharer_appid=sharer_app_id
            ).to_payload(),
            result_processor=response_parser(GetLiveNoticeReservationInfoResponse),
        )

    @renamed_keywords(
        talent_appid="talent_app_id",
        mini_program_appid="mini_program_app_id",
        sharer_appid="sharer_app_id",
    )
    @validate_request
    async def get_live_record_list(
        self,
        *,
        talent_app_id: str,
        mini_program_app_id: str,
        sharer_app_id: Optional[str] = None,
    ) -> GetLiveRecordListResponse:
        """接口英文名：getliverecordlist

        该接口用于获取带货者的直播列表。

        :param talent_app_id: 带货者的 appid。
        :type talent_app_id: str
        :param mini_program_app_id: 需要挂载的小程序appid【要和机构绑定】。
        :type mini_program_app_id: str
        :param sharer_app_id: 推客appid【为了生成某个推客推广的 link】。
        :type sharer_app_id: Optional[str]
        :returns: GetLiveRecordListResponse 对象中的 live_record_list 表示当前直播的直播数据。
        :rtype: GetLiveRecordListResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getliverecordlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_live_record_list",
            json=GetLiveRecordListRequest(
                talent_appid=talent_app_id,
                mini_program_appid=mini_program_app_id,
                sharer_appid=sharer_app_id,
            ).to_payload(),
            result_processor=response_parser(GetLiveRecordListResponse),
        )

    @renamed_keywords(talent_appid="talent_app_id", sharer_appid="sharer_app_id")
    @validate_request
    async def get_live_record_qr_code(
        self, *, talent_app_id: str, export_id: str, sharer_app_id: str
    ) -> GetLiveRecordQrCodeResponse:
        """接口英文名：getliverecordqrcode

        该接口用于为某个推客生成单个直播的推广二维码。

        :param talent_app_id: 带货者的 appid。
        :type talent_app_id: str
        :param export_id: 直播 id。
        :type export_id: str
        :param sharer_app_id: 推客的 appid。
        :type sharer_app_id: str
        :returns: GetLiveRecordQrCodeResponse 对象中的 qr_code_url 表示二维码的 url。
        :rtype: GetLiveRecordQrCodeResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getliverecordqrcode.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_live_record_qr_code",
            json=GetLiveRecordQrCodeRequest(
                talent_appid=talent_app_id,
                export_id=export_id,
                sharer_appid=sharer_app_id,
            ).to_payload(),
            result_processor=response_parser(GetLiveRecordQrCodeResponse),
        )

    @renamed_keywords(shop_appid="shop_app_id")
    @validate_request
    async def get_shop_live_commission_product_list(
        self,
        *,
        page_size: int,
        shop_app_id: str,
        promoter_id: str,
        promoter_type: int,
        next_key: Optional[str] = None,
    ) -> GetShopLiveCommissionProductListResponse:
        """接口英文名：getshoplivecommissionproductlist

        该接口用于获取小店关联账号的当前直播的自营商品列表。

        :param page_size: 一页获取多少个商品，最大 10。
        :type page_size: int
        :param shop_app_id: 小店的 appid。
        :type shop_app_id: str
        :param promoter_id: 关联账号的id，可从获取合作小店的关联账号列表中获取。
        :type promoter_id: str
        :param promoter_type: 关联账号类型【需要是视频号】。
        :type promoter_type: int
        :param next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        :type next_key: Optional[str]
        :returns: GetShopLiveCommissionProductListResponse 对象，包含 next_key、product_list、has_more。
        :rtype: GetShopLiveCommissionProductListResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getshoplivecommissionproductlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_shop_live_commission_product_list",
            json=GetShopLiveCommissionProductListRequest(
                next_key=next_key,
                page_size=page_size,
                shop_appid=shop_app_id,
                promoter_id=promoter_id,
                promoter_type=promoter_type,
            ).to_payload(),
            result_processor=response_parser(GetShopLiveCommissionProductListResponse),
        )

    @renamed_keywords(shop_appid="shop_app_id")
    @validate_request
    async def get_shop_live_notice_record_list(
        self, *, shop_app_id: str, promoter_id: str, promoter_type: int
    ) -> GetShopLiveNoticeRecordListResponse:
        """接口英文名：getshoplivenoticerecordlist

        该接口用于获取小店关联账号的预约直播列表。

        :param shop_app_id: 小店的 appid。
        :type shop_app_id: str
        :param promoter_id: 关联账号的id，可从获取合作小店的关联账号列表中获取。
        :type promoter_id: str
        :param promoter_type: 关联账号类型【需要是视频号】。
        :type promoter_type: int
        :returns: GetShopLiveNoticeRecordListResponse 对象中的 live_notice_record_list 表示直播预约数据。
        :rtype: GetShopLiveNoticeRecordListResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getshoplivenoticerecordlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_shop_live_notice_record_list",
            json=GetShopLiveNoticeRecordListRequest(
                shop_appid=shop_app_id,
                promoter_id=promoter_id,
                promoter_type=promoter_type,
            ).to_payload(),
            result_processor=response_parser(GetShopLiveNoticeRecordListResponse),
        )

    @renamed_keywords(shop_appid="shop_app_id", sharer_appid="sharer_app_id")
    @validate_request
    async def get_shop_live_notice_record_qr_code(
        self,
        *,
        shop_app_id: str,
        promoter_id: str,
        notice_id: str,
        sharer_app_id: str,
        promoter_type: int,
    ) -> GetShopLiveNoticeRecordQrCodeResponse:
        """接口英文名：getshoplivenoticerecordqrcode

        该接口用于为推客生成小店关联账号直播预约的推广二维码。

        :param shop_app_id: 小店的 appid。
        :type shop_app_id: str
        :param promoter_id: 关联账号的id，可从获取合作小店的关联账号列表中获取。
        :type promoter_id: str
        :param notice_id: 直播预约 id。
        :type notice_id: str
        :param sharer_app_id: 推客的 appid。
        :type sharer_app_id: str
        :param promoter_type: 关联账号类型【需要是视频号】。
        :type promoter_type: int
        :returns: GetShopLiveNoticeRecordQrCodeResponse 对象中的 qr_code_url 表示二维码的 url。
        :rtype: GetShopLiveNoticeRecordQrCodeResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getshoplivenoticerecordqrcode.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_shop_live_notice_record_qr_code",
            json=GetShopLiveNoticeRecordQrCodeRequest(
                shop_appid=shop_app_id,
                promoter_id=promoter_id,
                notice_id=notice_id,
                sharer_appid=sharer_app_id,
                promoter_type=promoter_type,
            ).to_payload(),
            result_processor=response_parser(GetShopLiveNoticeRecordQrCodeResponse),
        )

    @renamed_keywords(
        shop_appid="shop_app_id",
        mini_program_appid="mini_program_app_id",
        sharer_appid="sharer_app_id",
    )
    @validate_request
    async def get_shop_live_record_list(
        self,
        *,
        shop_app_id: str,
        promoter_id: str,
        mini_program_app_id: str,
        promoter_type: int,
        sharer_app_id: Optional[str] = None,
    ) -> GetShopLiveRecordListResponse:
        """接口英文名：getshopliverecordlist

        该接口用于获取小店关联账号的直播列表。

        :param shop_app_id: 小店的 appid。
        :type shop_app_id: str
        :param promoter_id: 关联账号的id，可从获取合作小店的关联账号列表中获取。
        :type promoter_id: str
        :param mini_program_app_id: 需要挂载的小程序appid【要和机构绑定】。
        :type mini_program_app_id: str
        :param promoter_type: 关联账号类型【需要是视频号】。
        :type promoter_type: int
        :param sharer_app_id: 推客appid【为了生成某个推客推广的 link】。
        :type sharer_app_id: Optional[str]
        :returns: GetShopLiveRecordListResponse 对象中的 live_record_list 表示前直播的直播数据。
        :rtype: GetShopLiveRecordListResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getshopliverecordlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_shop_live_record_list",
            json=GetShopLiveRecordListRequest(
                shop_appid=shop_app_id,
                promoter_id=promoter_id,
                mini_program_appid=mini_program_app_id,
                sharer_appid=sharer_app_id,
                promoter_type=promoter_type,
            ).to_payload(),
            result_processor=response_parser(GetShopLiveRecordListResponse),
        )

    @renamed_keywords(shop_appid="shop_app_id", sharer_appid="sharer_app_id")
    @validate_request
    async def get_shop_live_record_qr_code(
        self,
        *,
        shop_app_id: str,
        promoter_id: str,
        export_id: str,
        sharer_app_id: str,
        promoter_type: int,
    ) -> GetShopLiveRecordQrCodeResponse:
        """接口英文名：getshopliverecordqrcode

        该接口用于为推客生成小店关联账号直播的推广二维码。

        :param shop_app_id: 小店的 appid。
        :type shop_app_id: str
        :param promoter_id: 关联账号的id，可从获取合作小店的关联账号列表中获取。
        :type promoter_id: str
        :param export_id: 直播 id。
        :type export_id: str
        :param sharer_app_id: 推客的 appid。
        :type sharer_app_id: str
        :param promoter_type: 关联账号类型【需要是视频号】。
        :type promoter_type: int
        :returns: GetShopLiveRecordQrCodeResponse 对象中的 qr_code_url 表示二维码的 url。
        :rtype: GetShopLiveRecordQrCodeResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getshopliverecordqrcode.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_shop_live_record_qr_code",
            json=GetShopLiveRecordQrCodeRequest(
                shop_appid=shop_app_id,
                promoter_id=promoter_id,
                export_id=export_id,
                sharer_appid=sharer_app_id,
                promoter_type=promoter_type,
            ).to_payload(),
            result_processor=response_parser(GetShopLiveRecordQrCodeResponse),
        )

    @renamed_keywords(shop_appid="shop_app_id", sharer_appid="sharer_app_id")
    @validate_request
    async def get_shop_live_notice_promoter_share_link(
        self,
        *,
        shop_app_id: str,
        promoter_id: str,
        promoter_type: int,
        notice_id: str,
        sharer_app_id: str,
    ) -> GetShopLiveNoticePromoterShareLinkResponse:
        """接口英文名：getshoplivenoticepromotersharelink

        该接口用于为推客获取小店关联账号直播预约的推广参数。

        :param shop_app_id: 小店的 appid。
        :type shop_app_id: str
        :param promoter_id: 关联账号的id，可从获取合作小店的关联账号列表中获取。
        :type promoter_id: str
        :param promoter_type: 关联账号类型【需要是视频号】。
        :type promoter_type: int
        :param notice_id: 直播预约 id。
        :type notice_id: str
        :param sharer_app_id: 推客的 appid。
        :type sharer_app_id: str
        :returns: GetShopLiveNoticePromoterShareLinkResponse 对象中的 promoter_share_link 表示推广参数。
        :rtype: GetShopLiveNoticePromoterShareLinkResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getshoplivenoticepromotersharelink.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_shop_live_notice_promoter_share_link",
            json=GetShopLiveNoticePromoterShareLinkRequest(
                shop_appid=shop_app_id,
                promoter_id=promoter_id,
                promoter_type=promoter_type,
                notice_id=notice_id,
                sharer_appid=sharer_app_id,
            ).to_payload(),
            result_processor=response_parser(
                GetShopLiveNoticePromoterShareLinkResponse
            ),
        )

    @renamed_keywords(
        mini_program_appid="mini_program_app_id",
        talent_appid="talent_app_id",
        sharer_appid="sharer_app_id",
    )
    @validate_request
    async def get_live_notice_promoter_share_link(
        self,
        *,
        mini_program_app_id: str,
        notice_id: str,
        talent_app_id: str,
        sharer_app_id: str,
    ) -> GetLiveNoticePromoterShareLinkResponse:
        """接口英文名：getlivenoticepromotersharelink

        该接口用于生成某个带货者的用于直播预约的推广参数。

        :param mini_program_app_id: 需要挂在的小程序 appid【需要和机构绑定】。
        :type mini_program_app_id: str
        :param notice_id: 直播预约id。
        :type notice_id: str
        :param talent_app_id: 带货者的 appid。
        :type talent_app_id: str
        :param sharer_app_id: 推客appid。
        :type sharer_app_id: str
        :returns: GetLiveNoticePromoterShareLinkResponse 对象中的 promoter_share_link 表示推广参数。
        :rtype: GetLiveNoticePromoterShareLinkResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getlivenoticepromotersharelink.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_live_notice_promoter_share_link",
            json=GetLiveNoticePromoterShareLinkRequest(
                mini_program_appid=mini_program_app_id,
                notice_id=notice_id,
                talent_appid=talent_app_id,
                sharer_appid=sharer_app_id,
            ).to_payload(),
            result_processor=response_parser(GetLiveNoticePromoterShareLinkResponse),
        )

    @renamed_keywords(sharer_appid="sharer_app_id")
    @validate_request
    async def get_live_notice_stats(
        self, *, sharer_app_id: str, live_notice_id: str, start_time: int, end_time: int
    ) -> GetLiveNoticeStatsResponse:
        """接口英文名：getlivenoticestats

        该接口用于获取直播预告推广统计数据。

        :param sharer_app_id: 推客appid。
        :type sharer_app_id: str
        :param live_notice_id: 直播预告ID。
        :type live_notice_id: str
        :param start_time: 开始时间戳(秒)。
        :type start_time: int
        :param end_time: 结束时间戳(秒)。
        :type end_time: int
        :returns: GetLiveNoticeStatsResponse 对象，包含 notice_count、notice_user_count、join_count、join_user_count。
        :rtype: GetLiveNoticeStatsResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getlivenoticestats.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/promoteraction/getlivenoticestats",
            json=GetLiveNoticeStatsRequest(
                sharer_appid=sharer_app_id,
                live_notice_id=live_notice_id,
                start_time=start_time,
                end_time=end_time,
            ).to_payload(),
            result_processor=response_parser(GetLiveNoticeStatsResponse),
        )

    @renamed_keywords(sharer_appid="sharer_app_id")
    @validate_request
    async def get_promoter_live_stats(
        self, *, sharer_app_id: str, live_id: str, start_time: int, end_time: int
    ) -> GetPromoterLiveStatsResponse:
        """接口英文名：getpromoterlivestats

        该接口用于获取直播推广统计数据。

        :param sharer_app_id: 推客appid。
        :type sharer_app_id: str
        :param live_id: 直播ID。
        :type live_id: str
        :param start_time: 查询范围的开始时间戳(秒)。
        :type start_time: int
        :param end_time: 查询范围的结束时间戳(秒)。
        :type end_time: int
        :returns: GetPromoterLiveStatsResponse 对象，包含 share_count、share_user_count、join_count、join_user_count。
        :rtype: GetPromoterLiveStatsResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getpromoterlivestats.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/promoteraction/getlivestats",
            json=GetPromoterLiveStatsRequest(
                sharer_appid=sharer_app_id,
                live_id=live_id,
                start_time=start_time,
                end_time=end_time,
            ).to_payload(),
            result_processor=response_parser(GetPromoterLiveStatsResponse),
        )
