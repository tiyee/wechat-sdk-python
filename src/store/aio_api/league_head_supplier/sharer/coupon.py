# Generated from src/store/api/league_head_supplier/sharer/coupon.py by tools/generate_aio_api.py.
"""微信小店分享员优惠券接口."""

from typing import Optional

from .....core.request import renamed_keywords, validate_request
from .....core.responses import response_parser
from ....models.league_head_supplier.sharer.coupon import (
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
from ..._api import StoreAPI


class CouponAPI(StoreAPI):
    """微信小店分享员优惠券接口."""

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
        """接口英文名：getpromotecooperativecouponlist.

        该接口用于获取定向券ID列表。

        Args:
            page_size (int): 券数量，不能超过 200。
            shop_app_id (Optional[str]): 店铺id，填了只返回属于该店铺的券。
            next_key (Optional[str]): 分页参数，第一页为空，后面返回前面一页返回的数据。
            is_from_head_supplier (Optional[bool]): 是否查询这个机构提供的券。
            from_head_supplier_app_id (Optional[str]): 查询特定机构提供的券，仅在is_from_head_supplier为true的情况下有效。

        Returns:
            GetPromoteCooperativeCouponListResponse: 包含 next_key、coupons、has_more。

        Notes:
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
        """接口英文名：getpromotecoupondetail.

        该接口用于获取券ID对应的详情内容。

        Args:
            coupon_id (str): 券id。
            from_head_supplier_app_id (Optional[str]): 来源的机构，该机构通过“分发优惠券给其他机构”接口给予优惠券。

        Returns:
            GetPromoteCouponDetailResponse: 包含 coupon、next_key、has_more。

        Notes:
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
        """接口英文名：getpromotecouponpromotersharelink.

        该接口用于获取某个券ID对应的小程序内嵌微信小店优惠券推广参数。

        Args:
            coupon_id (str): 券id。
            sharer_app_id (Optional[str]): 推客的 appid，不传时生成只带机构参数的推广参数。
            from_head_supplier_app_id (Optional[str]): 来源的机构，该来源机构通过“分发优惠券给其他机构”接口给予优惠券。

        Returns:
            GetPromoteCouponPromoterShareLinkResponse: promoter_share_link 表示小程序内嵌微信小店优惠券的推广参数。

        Notes:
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
        """接口英文名：getpromotecouponqrcode.

        该接口用于获取某个券ID对应的推广二维码。

        Args:
            coupon_id (str): 券id。
            sharer_app_id (Optional[str]): 推客的 appid，不传时生成只带机构参数的券短链。
            from_head_supplier_app_id (Optional[str]): 来源的机构，该来源机构通过“分发优惠券给其他机构”接口给予优惠券。

        Returns:
            GetPromoteCouponQrCodeResponse: qr_code_url 表示二维码的链接内容。

        Notes:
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
        """接口英文名：getpromotecouponshortlink.

        该接口用于获取某个券ID对应的推广短链。

        Args:
            coupon_id (str): 券id。
            sharer_app_id (Optional[str]): 推客的 appid，不传时生成只带机构参数的券短链。
            from_head_supplier_app_id (Optional[str]): 来源的机构，该来源机构通过“分发优惠券给其他机构”接口给予本机构优惠券。

        Returns:
            GetPromoteCouponShortLinkResponse: short_link 表示短链。

        Notes:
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
        """接口英文名：getpromotepublishcouponlist.

        该接口用于获取公开券ID列表。

        Args:
            page_size (int): 券数量，不能超过 200。
            shop_app_id (Optional[str]): 店铺id，填了只返回属于该店铺的券。
            next_key (Optional[str]): 分页参数，第一页为空，后面返回前面一页返回的数据。

        Returns:
            GetPromotePublishCouponListResponse: 包含 next_key、coupons、has_more。

        Notes:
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
        """接口英文名：set_coupon_to_headsupplier.

        该接口用于分发优惠券给其他机构。

        Args:
            to_head_supplier_app_id (str): 优惠券的接收机构appid。
            coupon_id (str): 优惠券id，注意只能是商家给予的定向券，获取方式：获取定向券ID列表。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：get_coupon_to_headsupplier.

        该接口用于获取分发给其他机构的优惠券。

        Args:
            to_head_supplier_app_id (str): 券的接收机构。
            limit (int): 一页数量。
            page_context (str): 翻页参数，第一页放空。

        Returns:
            GetCouponToHeadSupplierResponse: 包含 list、page_context、total_count。

        Notes:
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
