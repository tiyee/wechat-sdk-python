# Generated from src/store/api/league_head_supplier/sharer/coupon.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.store.aio_api._api import StoreAPI
from wechat_sdk.store.models.league_head_supplier.sharer.coupon import (
    GetCouponToHeadSupplierRequest,
    GetCouponToHeadSupplierResponse,
    GetPromoteCooperativeCouponListRequest,
    GetPromoteCooperativeCouponListResponse,
    GetPromoteCouponDetailRequest,
    GetPromoteCouponDetailResponse,
    GetPromoteCouponPromoterShareLinkRequest,
    GetPromoteCouponPromoterShareLinkResponse,
    GetPromoteCouponQrCodeRequest,
    GetPromoteCouponQrCodeResponse,
    GetPromoteCouponShortLinkRequest,
    GetPromoteCouponShortLinkResponse,
    GetPromotePublishCouponListRequest,
    GetPromotePublishCouponListResponse,
    SetCouponToHeadSupplierRequest,
    StatusResponse,
)


class CouponAPI(StoreAPI):
    @renamed_keywords(
        shop_appid="shop_app_id", from_head_supplier_appid="from_head_supplier_app_id"
    )
    @validate_request
    async def get_promote_cooperative_coupon_list(
        self,
        *,
        page_size: int,
        shop_app_id: Optional[str] = None,
        next_key: Optional[str] = None,
        is_from_head_supplier: Optional[bool] = None,
        from_head_supplier_app_id: Optional[str] = None,
    ) -> GetPromoteCooperativeCouponListResponse:
        """接口英文名：getpromotecooperativecouponlist

        该接口用于获取定向券ID列表。

        :param page_size: 券数量，不能超过 200。
        :type page_size: int
        :param shop_app_id: 店铺id，填了只返回属于该店铺的券。
        :type shop_app_id: Optional[str]
        :param next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        :type next_key: Optional[str]
        :param is_from_head_supplier: 是否查询这个机构提供的券。
        :type is_from_head_supplier: Optional[bool]
        :param from_head_supplier_app_id: 查询特定机构提供的券，仅在is_from_head_supplier为true的情况下有效。
        :type from_head_supplier_app_id: Optional[str]
        :returns: GetPromoteCooperativeCouponListResponse 对象，包含 next_key、coupons、has_more。
        :rtype: GetPromoteCooperativeCouponListResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/coupon/api_getpromotecooperativecouponlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_cooperative_coupon_list",
            json=GetPromoteCooperativeCouponListRequest(
                shop_appid=shop_app_id,
                next_key=next_key,
                page_size=page_size,
                is_from_head_supplier=is_from_head_supplier,
                from_head_supplier_appid=from_head_supplier_app_id,
            ).to_payload(),
            result_processor=response_parser(GetPromoteCooperativeCouponListResponse),
        )

    @renamed_keywords(from_head_supplier_appid="from_head_supplier_app_id")
    @validate_request
    async def get_promote_coupon_detail(
        self, *, coupon_id: str, from_head_supplier_app_id: Optional[str] = None
    ) -> GetPromoteCouponDetailResponse:
        """接口英文名：getpromotecoupondetail

        该接口用于获取券ID对应的详情内容。

        :param coupon_id: 券id。
        :type coupon_id: str
        :param from_head_supplier_app_id: 来源的机构，该机构通过“分发优惠券给其他机构”接口给予优惠券。
        :type from_head_supplier_app_id: Optional[str]
        :returns: GetPromoteCouponDetailResponse 对象，包含 coupon、next_key、has_more。
        :rtype: GetPromoteCouponDetailResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/coupon/api_getpromotecoupondetail.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_coupon_detail",
            json=GetPromoteCouponDetailRequest(
                coupon_id=coupon_id, from_head_supplier_appid=from_head_supplier_app_id
            ).to_payload(),
            result_processor=response_parser(GetPromoteCouponDetailResponse),
        )

    @renamed_keywords(
        sharer_appid="sharer_app_id",
        from_head_supplier_appid="from_head_supplier_app_id",
    )
    @validate_request
    async def get_promote_coupon_promoter_share_link(
        self,
        *,
        coupon_id: str,
        sharer_app_id: Optional[str] = None,
        from_head_supplier_app_id: Optional[str] = None,
    ) -> GetPromoteCouponPromoterShareLinkResponse:
        """接口英文名：getpromotecouponpromotersharelink

        该接口用于获取某个券ID对应的小程序内嵌微信小店优惠券推广参数。

        :param coupon_id: 券id。
        :type coupon_id: str
        :param sharer_app_id: 推客的 appid，不传时生成只带机构参数的推广参数。
        :type sharer_app_id: Optional[str]
        :param from_head_supplier_app_id: 来源的机构，该来源机构通过“分发优惠券给其他机构”接口给予优惠券。
        :type from_head_supplier_app_id: Optional[str]
        :returns: GetPromoteCouponPromoterShareLinkResponse 对象中的 promoter_share_link 表示小程序内嵌微信小店优惠券的推广参数。
        :rtype: GetPromoteCouponPromoterShareLinkResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/coupon/api_getpromotecouponpromotersharelink.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_coupon_promoter_share_link",
            json=GetPromoteCouponPromoterShareLinkRequest(
                coupon_id=coupon_id,
                sharer_appid=sharer_app_id,
                from_head_supplier_appid=from_head_supplier_app_id,
            ).to_payload(),
            result_processor=response_parser(GetPromoteCouponPromoterShareLinkResponse),
        )

    @renamed_keywords(
        sharer_appid="sharer_app_id",
        from_head_supplier_appid="from_head_supplier_app_id",
    )
    @validate_request
    async def get_promote_coupon_qr_code(
        self,
        *,
        coupon_id: str,
        sharer_app_id: Optional[str] = None,
        from_head_supplier_app_id: Optional[str] = None,
    ) -> GetPromoteCouponQrCodeResponse:
        """接口英文名：getpromotecouponqrcode

        该接口用于获取某个券ID对应的推广二维码。

        :param coupon_id: 券id。
        :type coupon_id: str
        :param sharer_app_id: 推客的 appid，不传时生成只带机构参数的券短链。
        :type sharer_app_id: Optional[str]
        :param from_head_supplier_app_id: 来源的机构，该来源机构通过“分发优惠券给其他机构”接口给予优惠券。
        :type from_head_supplier_app_id: Optional[str]
        :returns: GetPromoteCouponQrCodeResponse 对象中的 qr_code_url 表示二维码的链接内容。
        :rtype: GetPromoteCouponQrCodeResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/coupon/api_getpromotecouponqrcode.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_coupon_qr_code",
            json=GetPromoteCouponQrCodeRequest(
                coupon_id=coupon_id,
                sharer_appid=sharer_app_id,
                from_head_supplier_appid=from_head_supplier_app_id,
            ).to_payload(),
            result_processor=response_parser(GetPromoteCouponQrCodeResponse),
        )

    @renamed_keywords(
        sharer_appid="sharer_app_id",
        from_head_supplier_appid="from_head_supplier_app_id",
    )
    @validate_request
    async def get_promote_coupon_short_link(
        self,
        *,
        coupon_id: str,
        sharer_app_id: Optional[str] = None,
        from_head_supplier_app_id: Optional[str] = None,
    ) -> GetPromoteCouponShortLinkResponse:
        """接口英文名：getpromotecouponshortlink

        该接口用于获取某个券ID对应的推广短链。

        :param coupon_id: 券id。
        :type coupon_id: str
        :param sharer_app_id: 推客的 appid，不传时生成只带机构参数的券短链。
        :type sharer_app_id: Optional[str]
        :param from_head_supplier_app_id: 来源的机构，该来源机构通过“分发优惠券给其他机构”接口给予本机构优惠券。
        :type from_head_supplier_app_id: Optional[str]
        :returns: GetPromoteCouponShortLinkResponse 对象中的 short_link 表示短链。
        :rtype: GetPromoteCouponShortLinkResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/coupon/api_getpromotecouponshortlink.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_coupon_short_link",
            json=GetPromoteCouponShortLinkRequest(
                coupon_id=coupon_id,
                sharer_appid=sharer_app_id,
                from_head_supplier_appid=from_head_supplier_app_id,
            ).to_payload(),
            result_processor=response_parser(GetPromoteCouponShortLinkResponse),
        )

    @renamed_keywords(shop_appid="shop_app_id")
    @validate_request
    async def get_promote_publish_coupon_list(
        self,
        *,
        page_size: int,
        shop_app_id: Optional[str] = None,
        next_key: Optional[str] = None,
    ) -> GetPromotePublishCouponListResponse:
        """接口英文名：getpromotepublishcouponlist

        该接口用于获取公开券ID列表。

        :param page_size: 券数量，不能超过 200。
        :type page_size: int
        :param shop_app_id: 店铺id，填了只返回属于该店铺的券。
        :type shop_app_id: Optional[str]
        :param next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        :type next_key: Optional[str]
        :returns: GetPromotePublishCouponListResponse 对象，包含 next_key、coupons、has_more。
        :rtype: GetPromotePublishCouponListResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/coupon/api_getpromotepublishcouponlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_public_coupon_list",
            json=GetPromotePublishCouponListRequest(
                shop_appid=shop_app_id, next_key=next_key, page_size=page_size
            ).to_payload(),
            result_processor=response_parser(GetPromotePublishCouponListResponse),
        )

    @renamed_keywords(to_head_supplier_appid="to_head_supplier_app_id")
    @validate_request
    async def set_coupon_to_head_supplier(
        self, *, to_head_supplier_app_id: str, coupon_id: str
    ) -> StatusResponse:
        """接口英文名：set_coupon_to_headsupplier

        该接口用于分发优惠券给其他机构。

        :param to_head_supplier_app_id: 优惠券的接收机构appid。
        :type to_head_supplier_app_id: str
        :param coupon_id: 优惠券id，注意只能是商家给予的定向券，获取方式：获取定向券ID列表。
        :type coupon_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/coupon/api_set_coupon_to_headsupplier.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/set_coupon_to_headsupplier",
            json=SetCouponToHeadSupplierRequest(
                to_head_supplier_appid=to_head_supplier_app_id, coupon_id=coupon_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(to_head_supplier_appid="to_head_supplier_app_id")
    @validate_request
    async def get_coupon_to_head_supplier(
        self, *, to_head_supplier_app_id: str, limit: int, page_context: str
    ) -> GetCouponToHeadSupplierResponse:
        """接口英文名：get_coupon_to_headsupplier

        该接口用于获取分发给其他机构的优惠券。

        :param to_head_supplier_app_id: 券的接收机构。
        :type to_head_supplier_app_id: str
        :param limit: 一页数量。
        :type limit: int
        :param page_context: 翻页参数，第一页放空。
        :type page_context: str
        :returns: GetCouponToHeadSupplierResponse 对象，包含 list、page_context、total_count。
        :rtype: GetCouponToHeadSupplierResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/coupon/api_get_coupon_to_headsupplier.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_coupon_to_headsupplier",
            json=GetCouponToHeadSupplierRequest(
                to_head_supplier_appid=to_head_supplier_app_id,
                limit=limit,
                page_context=page_context,
            ).to_payload(),
            result_processor=response_parser(GetCouponToHeadSupplierResponse),
        )
