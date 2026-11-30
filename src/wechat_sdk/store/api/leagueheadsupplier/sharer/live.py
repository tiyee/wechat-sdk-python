from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.leagueheadsupplier.sharer.live import (
    GetLivecommissionproductlistRequest,
    GetLivecommissionproductlistResponse,
    GetLiveNoticePromoterShareLinkRequest,
    GetLiveNoticePromoterShareLinkResponse,
    GetLiveNoticeRecordListRequest,
    GetLiveNoticeRecordListResponse,
    GetLiveNoticeRecordQrCodeRequest,
    GetLiveNoticeRecordQrCodeResponse,
    GetLivenoticereservationinfoRequest,
    GetLivenoticereservationinfoResponse,
    GetLivenoticestatsRequest,
    GetLivenoticestatsResponse,
    GetLiveprotectionqrcodeResponse,
    GetLiveRecordListRequest,
    GetLiveRecordListResponse,
    GetLiveRecordQrCodeRequest,
    GetLiveRecordQrCodeResponse,
    GetPromoterlivestatsRequest,
    GetPromoterlivestatsResponse,
    GetShoplivecommissionproductlistRequest,
    GetShoplivecommissionproductlistResponse,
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
    def getliveprotectionqrcode(
        self,
    ) -> AccountResponse[GetLiveprotectionqrcodeResponse]:
        """接口英文名：getliveprotectionqrcode

        该接口用于获取直播大场保护的提报二维码。

        :returns: GetLiveprotectionqrcodeResponse 对象中的 qrcode_url 表示二维码的 url。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetLiveprotectionqrcodeResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getliveprotectionqrcode.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/headsupplier/liveprotection/getqrcode",
            result_processor=account_response_parser(GetLiveprotectionqrcodeResponse),
        )

    @validate_request
    def getlivecommissionproductlist(
        self, *, talent_appid: str, page_size: int, next_key: Optional[str] = None
    ) -> AccountResponse[GetLivecommissionproductlistResponse]:
        """接口英文名：getlivecommissionproductlist

        该接口用于获取某个带货者当前直播的带货商品列表。

        :param talent_appid: 带货者的 appid。
        :type talent_appid: str
        :param page_size: 一页获取多少个商品，最大 10。
        :type page_size: int
        :param next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        :type next_key: Optional[str]
        :returns: GetLivecommissionproductlistResponse 对象，包含 next_key、has_more、product_list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetLivecommissionproductlistResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getlivecommissionproductlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/get_live_commission_product_list",
            json=GetLivecommissionproductlistRequest(
                talent_appid=talent_appid, next_key=next_key, page_size=page_size
            ).to_payload(),
            result_processor=account_response_parser(
                GetLivecommissionproductlistResponse
            ),
        )

    @validate_request
    def getlivenoticerecordlist(
        self, *, talent_appid: str
    ) -> AccountResponse[GetLiveNoticeRecordListResponse]:
        """接口英文名：getlivenoticerecordlist

        该接口用于获取带货者的直播预约列表。

        :param talent_appid: 带货者的 appid。
        :type talent_appid: str
        :returns: GetLiveNoticeRecordListResponse 对象中的 live_notice_record_list 表示直播预约数据。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetLiveNoticeRecordListResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getlivenoticerecordlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/get_live_notice_record_list",
            json=GetLiveNoticeRecordListRequest(talent_appid=talent_appid).to_payload(),
            result_processor=account_response_parser(GetLiveNoticeRecordListResponse),
        )

    @validate_request
    def getlivenoticerecordqrcode(
        self, *, talent_appid: str, notice_id: str, sharer_appid: str
    ) -> AccountResponse[GetLiveNoticeRecordQrCodeResponse]:
        """接口英文名：getlivenoticerecordqrcode

        该接口用于为某个推客生成单个直播预约的推广二维码。

        :param talent_appid: 带货者的 appid。
        :type talent_appid: str
        :param notice_id: 直播预约 id。
        :type notice_id: str
        :param sharer_appid: 推客的 appid。
        :type sharer_appid: str
        :returns: GetLiveNoticeRecordQrCodeResponse 对象中的 qrcode_url 表示二维码的 url。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetLiveNoticeRecordQrCodeResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getlivenoticerecordqrcode.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/get_live_notice_record_qr_code",
            json=GetLiveNoticeRecordQrCodeRequest(
                talent_appid=talent_appid,
                notice_id=notice_id,
                sharer_appid=sharer_appid,
            ).to_payload(),
            result_processor=account_response_parser(GetLiveNoticeRecordQrCodeResponse),
        )

    @validate_request
    def getlivenoticereservationinfo(
        self, *, live_notice_id: str, sharer_appid: str
    ) -> AccountResponse[GetLivenoticereservationinfoResponse]:
        """接口英文名：getlivenoticereservationinfo

        该接口用于获取直播预约的单个推客的推广预约人数。

        :param live_notice_id: 直播预约id。
        :type live_notice_id: str
        :param sharer_appid: 推客 appid。
        :type sharer_appid: str
        :returns: GetLivenoticereservationinfoResponse 对象中的 count 表示预约人数。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetLivenoticereservationinfoResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getlivenoticereservationinfo.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/get_live_notice_reservation_info",
            json=GetLivenoticereservationinfoRequest(
                live_notice_id=live_notice_id, sharer_appid=sharer_appid
            ).to_payload(),
            result_processor=account_response_parser(
                GetLivenoticereservationinfoResponse
            ),
        )

    @validate_request
    def getliverecordlist(
        self,
        *,
        talent_appid: str,
        mini_program_appid: str,
        sharer_appid: Optional[str] = None,
    ) -> AccountResponse[GetLiveRecordListResponse]:
        """接口英文名：getliverecordlist

        该接口用于获取带货者的直播列表。

        :param talent_appid: 带货者的 appid。
        :type talent_appid: str
        :param mini_program_appid: 需要挂载的小程序appid【要和机构绑定】。
        :type mini_program_appid: str
        :param sharer_appid: 推客appid【为了生成某个推客推广的 link】。
        :type sharer_appid: Optional[str]
        :returns: GetLiveRecordListResponse 对象中的 live_record_list 表示当前直播的直播数据。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetLiveRecordListResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getliverecordlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/get_live_record_list",
            json=GetLiveRecordListRequest(
                talent_appid=talent_appid,
                mini_program_appid=mini_program_appid,
                sharer_appid=sharer_appid,
            ).to_payload(),
            result_processor=account_response_parser(GetLiveRecordListResponse),
        )

    @validate_request
    def getliverecordqrcode(
        self, *, talent_appid: str, export_id: str, sharer_appid: str
    ) -> AccountResponse[GetLiveRecordQrCodeResponse]:
        """接口英文名：getliverecordqrcode

        该接口用于为某个推客生成单个直播的推广二维码。

        :param talent_appid: 带货者的 appid。
        :type talent_appid: str
        :param export_id: 直播 id。
        :type export_id: str
        :param sharer_appid: 推客的 appid。
        :type sharer_appid: str
        :returns: GetLiveRecordQrCodeResponse 对象中的 qrcode_url 表示二维码的 url。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetLiveRecordQrCodeResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getliverecordqrcode.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/get_live_record_qr_code",
            json=GetLiveRecordQrCodeRequest(
                talent_appid=talent_appid,
                export_id=export_id,
                sharer_appid=sharer_appid,
            ).to_payload(),
            result_processor=account_response_parser(GetLiveRecordQrCodeResponse),
        )

    @validate_request
    def getshoplivecommissionproductlist(
        self,
        *,
        page_size: int,
        shop_appid: str,
        promoter_id: str,
        promoter_type: int,
        next_key: Optional[str] = None,
    ) -> AccountResponse[GetShoplivecommissionproductlistResponse]:
        """接口英文名：getshoplivecommissionproductlist

        该接口用于获取小店关联账号的当前直播的自营商品列表。

        :param page_size: 一页获取多少个商品，最大 10。
        :type page_size: int
        :param shop_appid: 小店的 appid。
        :type shop_appid: str
        :param promoter_id: 关联账号的id，可从获取合作小店的关联账号列表中获取。
        :type promoter_id: str
        :param promoter_type: 关联账号类型【需要是视频号】。
        :type promoter_type: int
        :param next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        :type next_key: Optional[str]
        :returns: GetShoplivecommissionproductlistResponse 对象，包含 next_key、product_list、has_more。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetShoplivecommissionproductlistResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getshoplivecommissionproductlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/get_shop_live_commission_product_list",
            json=GetShoplivecommissionproductlistRequest(
                next_key=next_key,
                page_size=page_size,
                shop_appid=shop_appid,
                promoter_id=promoter_id,
                promoter_type=promoter_type,
            ).to_payload(),
            result_processor=account_response_parser(
                GetShoplivecommissionproductlistResponse
            ),
        )

    @validate_request
    def getshoplivenoticerecordlist(
        self, *, shop_appid: str, promoter_id: str, promoter_type: int
    ) -> AccountResponse[GetShopLiveNoticeRecordListResponse]:
        """接口英文名：getshoplivenoticerecordlist

        该接口用于获取小店关联账号的预约直播列表。

        :param shop_appid: 小店的 appid。
        :type shop_appid: str
        :param promoter_id: 关联账号的id，可从获取合作小店的关联账号列表中获取。
        :type promoter_id: str
        :param promoter_type: 关联账号类型【需要是视频号】。
        :type promoter_type: int
        :returns: GetShopLiveNoticeRecordListResponse 对象中的 live_notice_record_list 表示直播预约数据。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetShopLiveNoticeRecordListResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getshoplivenoticerecordlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/get_shop_live_notice_record_list",
            json=GetShopLiveNoticeRecordListRequest(
                shop_appid=shop_appid,
                promoter_id=promoter_id,
                promoter_type=promoter_type,
            ).to_payload(),
            result_processor=account_response_parser(
                GetShopLiveNoticeRecordListResponse
            ),
        )

    @validate_request
    def getshoplivenoticerecordqrcode(
        self,
        *,
        shop_appid: str,
        promoter_id: str,
        notice_id: str,
        sharer_appid: str,
        promoter_type: int,
    ) -> AccountResponse[GetShopLiveNoticeRecordQrCodeResponse]:
        """接口英文名：getshoplivenoticerecordqrcode

        该接口用于为推客生成小店关联账号直播预约的推广二维码。

        :param shop_appid: 小店的 appid。
        :type shop_appid: str
        :param promoter_id: 关联账号的id，可从获取合作小店的关联账号列表中获取。
        :type promoter_id: str
        :param notice_id: 直播预约 id。
        :type notice_id: str
        :param sharer_appid: 推客的 appid。
        :type sharer_appid: str
        :param promoter_type: 关联账号类型【需要是视频号】。
        :type promoter_type: int
        :returns: GetShopLiveNoticeRecordQrCodeResponse 对象中的 qrcode_url 表示二维码的 url。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetShopLiveNoticeRecordQrCodeResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getshoplivenoticerecordqrcode.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/get_shop_live_notice_record_qr_code",
            json=GetShopLiveNoticeRecordQrCodeRequest(
                shop_appid=shop_appid,
                promoter_id=promoter_id,
                notice_id=notice_id,
                sharer_appid=sharer_appid,
                promoter_type=promoter_type,
            ).to_payload(),
            result_processor=account_response_parser(
                GetShopLiveNoticeRecordQrCodeResponse
            ),
        )

    @validate_request
    def getshopliverecordlist(
        self,
        *,
        shop_appid: str,
        promoter_id: str,
        mini_program_appid: str,
        promoter_type: int,
        sharer_appid: Optional[str] = None,
    ) -> AccountResponse[GetShopLiveRecordListResponse]:
        """接口英文名：getshopliverecordlist

        该接口用于获取小店关联账号的直播列表。

        :param shop_appid: 小店的 appid。
        :type shop_appid: str
        :param promoter_id: 关联账号的id，可从获取合作小店的关联账号列表中获取。
        :type promoter_id: str
        :param mini_program_appid: 需要挂载的小程序appid【要和机构绑定】。
        :type mini_program_appid: str
        :param promoter_type: 关联账号类型【需要是视频号】。
        :type promoter_type: int
        :param sharer_appid: 推客appid【为了生成某个推客推广的 link】。
        :type sharer_appid: Optional[str]
        :returns: GetShopLiveRecordListResponse 对象中的 live_record_list 表示前直播的直播数据。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetShopLiveRecordListResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getshopliverecordlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/get_shop_live_record_list",
            json=GetShopLiveRecordListRequest(
                shop_appid=shop_appid,
                promoter_id=promoter_id,
                mini_program_appid=mini_program_appid,
                sharer_appid=sharer_appid,
                promoter_type=promoter_type,
            ).to_payload(),
            result_processor=account_response_parser(GetShopLiveRecordListResponse),
        )

    @validate_request
    def getshopliverecordqrcode(
        self,
        *,
        shop_appid: str,
        promoter_id: str,
        export_id: str,
        sharer_appid: str,
        promoter_type: int,
    ) -> AccountResponse[GetShopLiveRecordQrCodeResponse]:
        """接口英文名：getshopliverecordqrcode

        该接口用于为推客生成小店关联账号直播的推广二维码。

        :param shop_appid: 小店的 appid。
        :type shop_appid: str
        :param promoter_id: 关联账号的id，可从获取合作小店的关联账号列表中获取。
        :type promoter_id: str
        :param export_id: 直播 id。
        :type export_id: str
        :param sharer_appid: 推客的 appid。
        :type sharer_appid: str
        :param promoter_type: 关联账号类型【需要是视频号】。
        :type promoter_type: int
        :returns: GetShopLiveRecordQrCodeResponse 对象中的 qrcode_url 表示二维码的 url。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetShopLiveRecordQrCodeResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getshopliverecordqrcode.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/get_shop_live_record_qr_code",
            json=GetShopLiveRecordQrCodeRequest(
                shop_appid=shop_appid,
                promoter_id=promoter_id,
                export_id=export_id,
                sharer_appid=sharer_appid,
                promoter_type=promoter_type,
            ).to_payload(),
            result_processor=account_response_parser(GetShopLiveRecordQrCodeResponse),
        )

    @validate_request
    def getshoplivenoticepromotersharelink(
        self,
        *,
        shop_appid: str,
        promoter_id: str,
        promoter_type: int,
        notice_id: str,
        sharer_appid: str,
    ) -> AccountResponse[GetShopLiveNoticePromoterShareLinkResponse]:
        """接口英文名：getshoplivenoticepromotersharelink

        该接口用于为推客获取小店关联账号直播预约的推广参数。

        :param shop_appid: 小店的 appid。
        :type shop_appid: str
        :param promoter_id: 关联账号的id，可从获取合作小店的关联账号列表中获取。
        :type promoter_id: str
        :param promoter_type: 关联账号类型【需要是视频号】。
        :type promoter_type: int
        :param notice_id: 直播预约 id。
        :type notice_id: str
        :param sharer_appid: 推客的 appid。
        :type sharer_appid: str
        :returns: GetShopLiveNoticePromoterShareLinkResponse 对象中的 promoter_share_link 表示推广参数。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetShopLiveNoticePromoterShareLinkResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getshoplivenoticepromotersharelink.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/get_shop_live_notice_promoter_share_link",
            json=GetShopLiveNoticePromoterShareLinkRequest(
                shop_appid=shop_appid,
                promoter_id=promoter_id,
                promoter_type=promoter_type,
                notice_id=notice_id,
                sharer_appid=sharer_appid,
            ).to_payload(),
            result_processor=account_response_parser(
                GetShopLiveNoticePromoterShareLinkResponse
            ),
        )

    @validate_request
    def getlivenoticepromotersharelink(
        self,
        *,
        mini_program_appid: str,
        notice_id: str,
        talent_appid: str,
        sharer_appid: str,
    ) -> AccountResponse[GetLiveNoticePromoterShareLinkResponse]:
        """接口英文名：getlivenoticepromotersharelink

        该接口用于生成某个带货者的用于直播预约的推广参数。

        :param mini_program_appid: 需要挂在的小程序 appid【需要和机构绑定】。
        :type mini_program_appid: str
        :param notice_id: 直播预约id。
        :type notice_id: str
        :param talent_appid: 带货者的 appid。
        :type talent_appid: str
        :param sharer_appid: 推客appid。
        :type sharer_appid: str
        :returns: GetLiveNoticePromoterShareLinkResponse 对象中的 promoter_share_link 表示推广参数。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetLiveNoticePromoterShareLinkResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getlivenoticepromotersharelink.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/get_live_notice_promoter_share_link",
            json=GetLiveNoticePromoterShareLinkRequest(
                mini_program_appid=mini_program_appid,
                notice_id=notice_id,
                talent_appid=talent_appid,
                sharer_appid=sharer_appid,
            ).to_payload(),
            result_processor=account_response_parser(
                GetLiveNoticePromoterShareLinkResponse
            ),
        )

    @validate_request
    def getlivenoticestats(
        self, *, sharer_appid: str, live_notice_id: str, start_time: int, end_time: int
    ) -> AccountResponse[GetLivenoticestatsResponse]:
        """接口英文名：getlivenoticestats

        该接口用于获取直播预告推广统计数据。

        :param sharer_appid: 推客appid。
        :type sharer_appid: str
        :param live_notice_id: 直播预告ID。
        :type live_notice_id: str
        :param start_time: 开始时间戳(秒)。
        :type start_time: int
        :param end_time: 结束时间戳(秒)。
        :type end_time: int
        :returns: GetLivenoticestatsResponse 对象，包含 notice_count、notice_user_count、join_count、join_user_count。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetLivenoticestatsResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getlivenoticestats.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/headsupplier/promoteraction/getlivenoticestats",
            json=GetLivenoticestatsRequest(
                sharer_appid=sharer_appid,
                live_notice_id=live_notice_id,
                start_time=start_time,
                end_time=end_time,
            ).to_payload(),
            result_processor=account_response_parser(GetLivenoticestatsResponse),
        )

    @validate_request
    def getpromoterlivestats(
        self, *, sharer_appid: str, live_id: str, start_time: int, end_time: int
    ) -> AccountResponse[GetPromoterlivestatsResponse]:
        """接口英文名：getpromoterlivestats

        该接口用于获取直播推广统计数据。

        :param sharer_appid: 推客appid。
        :type sharer_appid: str
        :param live_id: 直播ID。
        :type live_id: str
        :param start_time: 查询范围的开始时间戳(秒)。
        :type start_time: int
        :param end_time: 查询范围的结束时间戳(秒)。
        :type end_time: int
        :returns: GetPromoterlivestatsResponse 对象，包含 share_count、share_user_count、join_count、join_user_count。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetPromoterlivestatsResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getpromoterlivestats.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/headsupplier/promoteraction/getlivestats",
            json=GetPromoterlivestatsRequest(
                sharer_appid=sharer_appid,
                live_id=live_id,
                start_time=start_time,
                end_time=end_time,
            ).to_payload(),
            result_processor=account_response_parser(GetPromoterlivestatsResponse),
        )
