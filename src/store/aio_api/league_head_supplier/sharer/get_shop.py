# Generated from src/store/api/league_head_supplier/sharer/get_shop.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import JSON, renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.store.aio_api._api import StoreAPI
from wechat_sdk.store.models.league_head_supplier.sharer.get_shop import (
    GetProductPromotionLinkInfoRequest,
    GetProductPromotionLinkInfoResponse,
    GetProductPromotionQrCodeInfoRequest,
    GetProductPromotionQrCodeInfoResponse,
    GetPromoteProductDetailRequest,
    GetPromoteProductDetailResponse,
    GetPromoteProductListRequest,
    GetPromoteProductListResponse,
    GetPromoterProductShareStatsRequest,
    GetPromoterProductShareStatsResponse,
    GetPromoterSingleProductPromotionInfoRequest,
    GetPromoterSingleProductPromotionInfoResponse,
    GetSharerProductCommissionInfoRequest,
    GetSharerProductCommissionInfoResponse,
    SetSharerProductCommissionInfoRequest,
    StatusResponse,
)


class GetShopAPI(StoreAPI):
    @renamed_keywords(
        sharer_appid="sharer_app_id",
        sharer_openid="sharer_open_id",
        shop_appid="shop_app_id",
        head_supplier_appid="head_supplier_app_id",
    )
    @validate_request
    async def get_product_promotion_link_info(
        self,
        *,
        sharer_app_id: Optional[str] = None,
        sharer_open_id: Optional[str] = None,
        product_id: Optional[int] = None,
        shop_app_id: Optional[str] = None,
        product_short_link: Optional[str] = None,
        head_supplier_app_id: Optional[str] = None,
    ) -> GetProductPromotionLinkInfoResponse:
        """接口英文名：getproductpromotionlinkinfo

        该接口用于获取推客对某个商品的推广短链。

        :param sharer_app_id: 推客 appid，和sharer_openid二选一。
        :type sharer_app_id: Optional[str]
        :param sharer_open_id: 推客在小程序中的openid。
        :type sharer_open_id: Optional[str]
        :param product_id: 商品 id，如果使用该参数，需要传入shop_appid。
        :type product_id: Optional[int]
        :param shop_app_id: 商品所属店铺 appid。
        :type shop_app_id: Optional[str]
        :param product_short_link: 商品短链，和 product_id 二选一。
        :type product_short_link: Optional[str]
        :param head_supplier_app_id: 商品所属供货机构appid。
        :type head_supplier_app_id: Optional[str]
        :returns: GetProductPromotionLinkInfoResponse 对象，包含 short_link、http_short_link、product_id、shop_app_id。
        :rtype: GetProductPromotionLinkInfoResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/getshop/api_getproductpromotionlinkinfo.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_product_promotion_link_info",
            json=GetProductPromotionLinkInfoRequest(
                sharer_appid=sharer_app_id,
                sharer_openid=sharer_open_id,
                product_id=product_id,
                shop_appid=shop_app_id,
                product_short_link=product_short_link,
                head_supplier_appid=head_supplier_app_id,
            ).to_payload(),
            result_processor=response_parser(GetProductPromotionLinkInfoResponse),
        )

    @renamed_keywords(
        sharer_appid="sharer_app_id",
        sharer_openid="sharer_open_id",
        shop_appid="shop_app_id",
        head_supplier_appid="head_supplier_app_id",
    )
    @validate_request
    async def get_product_promotion_qr_code_info(
        self,
        *,
        sharer_app_id: Optional[str] = None,
        sharer_open_id: Optional[str] = None,
        product_id: Optional[int] = None,
        shop_app_id: Optional[str] = None,
        product_short_link: Optional[str] = None,
        head_supplier_app_id: Optional[str] = None,
    ) -> GetProductPromotionQrCodeInfoResponse:
        """接口英文名：getproductpromotionqrcodeinfo

        该接口用于获取推客对某个商品的推广二维码。

        :param sharer_app_id: 推客 appid，和sharer_openid二选一。
        :type sharer_app_id: Optional[str]
        :param sharer_open_id: 推客在小程序中的openid。
        :type sharer_open_id: Optional[str]
        :param product_id: 商品 id，如果使用该参数，需要传入shop_appid。
        :type product_id: Optional[int]
        :param shop_app_id: 商品所属店铺 appid。
        :type shop_app_id: Optional[str]
        :param product_short_link: 商品短链，和 product_id 二选一。
        :type product_short_link: Optional[str]
        :param head_supplier_app_id: 商品所属供货机构appid。
        :type head_supplier_app_id: Optional[str]
        :returns: GetProductPromotionQrCodeInfoResponse 对象中的 qr_code_url 表示推广二维码。
        :rtype: GetProductPromotionQrCodeInfoResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/getshop/api_getproductpromotionqrcodeinfo.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_product_promotion_qrcode_info",
            json=GetProductPromotionQrCodeInfoRequest(
                sharer_appid=sharer_app_id,
                sharer_openid=sharer_open_id,
                product_id=product_id,
                shop_appid=shop_app_id,
                product_short_link=product_short_link,
                head_supplier_appid=head_supplier_app_id,
            ).to_payload(),
            result_processor=response_parser(GetProductPromotionQrCodeInfoResponse),
        )

    @renamed_keywords(
        shop_appid="shop_app_id", head_supplier_appid="head_supplier_app_id"
    )
    @validate_request
    async def get_promote_product_detail(
        self,
        *,
        shop_app_id: str,
        plan_type: int,
        product_id: int,
        get_available_coupon: Optional[bool] = None,
        head_supplier_app_id: Optional[str] = None,
        custom_token: Optional[str] = None,
    ) -> GetPromoteProductDetailResponse:
        """接口英文名：getpromoteproductdetail

        该接口用于获取可推广的商品详情。

        :param shop_app_id: 店铺 AppID。
        :type shop_app_id: str
        :param plan_type: 合作计划类型。
        :type plan_type: int
        :param product_id: 商品 ID。
        :type product_id: int
        :param get_available_coupon: 是否同时查询可用优惠券。
        :type get_available_coupon: Optional[bool]
        :param head_supplier_app_id: 带货机构的 AppID。
        :type head_supplier_app_id: Optional[str]
        :param custom_token: 调用方携带的自定义标识。
        :type custom_token: Optional[str]
        :returns: GetPromoteProductDetailResponse 对象，包含 product、cooperative_coupons、publish_coupons。
        :rtype: GetPromoteProductDetailResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/getshop/api_getpromoteproductdetail.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_promote_product_detail",
            json=GetPromoteProductDetailRequest(
                shop_appid=shop_app_id,
                plan_type=plan_type,
                product_id=product_id,
                get_available_coupon=get_available_coupon,
                head_supplier_appid=head_supplier_app_id,
                custom_token=custom_token,
            ).to_payload(),
            result_processor=response_parser(GetPromoteProductDetailResponse),
        )

    @renamed_keywords(
        shop_appid="shop_app_id", from_head_supplier_appid="from_head_supplier_app_id"
    )
    @validate_request
    async def get_promote_product_list(
        self,
        *,
        shop_app_id: Optional[str] = None,
        plan_type: Optional[int] = None,
        spu_item_condition: Optional[JSON] = None,
        category: Optional[JSON] = None,
        keyword: Optional[str] = None,
        page_size: Optional[int] = None,
        next_key: Optional[str] = None,
        from_head_supplier_app_id: Optional[str] = None,
    ) -> GetPromoteProductListResponse:
        """接口英文名：getpromoteproductlist

        该接口用于获取可推广的商品id列表。

        :param shop_app_id: 查询某个店铺下的推广商品。
        :type shop_app_id: Optional[str]
        :param plan_type: 商品的计划类型 1：定向计划 2：公开计划 3: 机构定向计划 4: 机构普通计划。
        :type plan_type: Optional[int]
        :param spu_item_condition: 商品查询条件。

            - selling_price_range（对象，售卖价区间，单位是分）
            - monthly_sales_range（对象，月销量区间）
            - flags（列表）
            - service_fee_rate_range（对象，服务费率区间，单位是10万分之）
            - commission_rate_range（对象，佣金率区间，单位是10万分之）
            - promote_time_range（对象，推广时间范围）
            - shop_score_range（对象，店铺分范围）
            - good_evaluation_ratio_range（对象，好评率范围）

        :type spu_item_condition: Optional[JSON]
        :param category: 商品类目查询条件（定向计划不支持）。

            - category_id（数值，商品类目）
            - category_name（str，商品类目名称，可填空）
            - category_ids_1（一级类目列表）
            - category_ids_2（二级类目列表）
            - category_ids_3（三级类目列表）

        :type category: Optional[JSON]
        :param keyword: 搜索关键词。
        :type keyword: Optional[str]
        :param page_size: 一页获取多少个商品，最大 20。
        :type page_size: Optional[int]
        :param next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        :type next_key: Optional[str]
        :param from_head_supplier_app_id: 来源机构筛选，当商品是机构公开或定向时有效。
        :type from_head_supplier_app_id: Optional[str]
        :returns: GetPromoteProductListResponse 对象，包含 product_list、next_key。
        :rtype: GetPromoteProductListResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/getshop/api_getpromoteproductlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_promote_product_list",
            json=GetPromoteProductListRequest(
                shop_appid=shop_app_id,
                plan_type=plan_type,
                spu_item_condition=spu_item_condition,
                category=category,
                keyword=keyword,
                page_size=page_size,
                next_key=next_key,
                from_head_supplier_appid=from_head_supplier_app_id,
            ).to_payload(),
            result_processor=response_parser(GetPromoteProductListResponse),
        )

    @renamed_keywords(
        sharer_appid="sharer_app_id",
        sharer_openid="sharer_open_id",
        shop_appid="shop_app_id",
        head_supplier_appid="head_supplier_app_id",
    )
    @validate_request
    async def get_promoter_single_product_promotion_info(
        self,
        *,
        sharer_app_id: Optional[str] = None,
        sharer_open_id: Optional[str] = None,
        product_id: Optional[int] = None,
        shop_app_id: Optional[str] = None,
        product_short_link: Optional[str] = None,
        head_supplier_app_id: Optional[str] = None,
        custom_token: Optional[str] = None,
    ) -> GetPromoterSingleProductPromotionInfoResponse:
        """接口英文名：getpromotersingleproductpromotioninfo

        该接口用于获取某个推客某个商品的内嵌商品卡片product_promotion_link。

        :param sharer_app_id: 推客 appid，和sharer_openid二选一。
        :type sharer_app_id: Optional[str]
        :param sharer_open_id: 推客在小程序中的openid。
        :type sharer_open_id: Optional[str]
        :param product_id: 商品 id，如果使用该参数，需要传入shop_appid。
        :type product_id: Optional[int]
        :param shop_app_id: 商品所属店铺 appid。
        :type shop_app_id: Optional[str]
        :param product_short_link: 商品短链，和 product_id 二选一。
        :type product_short_link: Optional[str]
        :param head_supplier_app_id: 商品所属供货机构appid。
        :type head_supplier_app_id: Optional[str]
        :param custom_token: 自定义关联参数，最多 128 个字符。商品卡分享直接成交时，订单详情会带回该值。
        :type custom_token: Optional[str]
        :returns: GetPromoterSingleProductPromotionInfoResponse 对象中的 product_promotion_link 表示内嵌商品卡片的推广参数。
        :rtype: GetPromoterSingleProductPromotionInfoResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/getshop/api_getpromotersingleproductpromotioninfo.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_promoter_single_product_promotion_info",
            json=GetPromoterSingleProductPromotionInfoRequest(
                sharer_appid=sharer_app_id,
                sharer_openid=sharer_open_id,
                product_id=product_id,
                shop_appid=shop_app_id,
                product_short_link=product_short_link,
                head_supplier_appid=head_supplier_app_id,
                custom_token=custom_token,
            ).to_payload(),
            result_processor=response_parser(
                GetPromoterSingleProductPromotionInfoResponse
            ),
        )

    @renamed_keywords(sharer_appid="sharer_app_id")
    @validate_request
    async def get_sharer_product_commission_info(
        self, *, sharer_app_id: str, product_id: int
    ) -> GetSharerProductCommissionInfoResponse:
        """接口英文名：getsharerproductcommissioninfo

        该接口用于获取推客的某个商品的推广分佣比例。

        :param sharer_app_id: 推客在微信电商平台注册的身份标识。
        :type sharer_app_id: str
        :param product_id: 要设置的商品 id。
        :type product_id: int
        :returns: GetSharerProductCommissionInfoResponse 对象，包含 commission_ratio、is_set。
        :rtype: GetSharerProductCommissionInfoResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/getshop/api_getsharerproductcommissioninfo.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_sharer_product_commission_info",
            json=GetSharerProductCommissionInfoRequest(
                sharer_appid=sharer_app_id, product_id=product_id
            ).to_payload(),
            result_processor=response_parser(GetSharerProductCommissionInfoResponse),
        )

    @renamed_keywords(sharer_appid="sharer_app_id")
    @validate_request
    async def set_sharer_product_commission_info(
        self, *, sharer_app_id: str, commission_ratio: str, product_id: int
    ) -> StatusResponse:
        """接口英文名：setsharerproductcommissioninfo

        该接口用于设置推客的单个商品的分佣比例信息。

        :param sharer_app_id: 推客在微信电商平台注册的身份标识。
        :type sharer_app_id: str
        :param commission_ratio: 平台分佣时的分佣比例，范围为【100000 - 1000000】，代表【10%-100%】。
        :type commission_ratio: str
        :param product_id: 要设置的商品 id。
        :type product_id: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/getshop/api_setsharerproductcommissioninfo.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/set_sharer_product_commission_info",
            json=SetSharerProductCommissionInfoRequest(
                sharer_appid=sharer_app_id,
                commission_ratio=commission_ratio,
                product_id=product_id,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(sharer_appid="sharer_app_id")
    @validate_request
    async def get_promoter_product_share_stats(
        self, *, sharer_app_id: str, product_id: int, start_time: int, end_time: int
    ) -> GetPromoterProductShareStatsResponse:
        """接口英文名：getpromoterproductsharestats

        该接口用于获取商品推广统计数据。

        :param sharer_app_id: 推客appid。
        :type sharer_app_id: str
        :param product_id: 商品ID。
        :type product_id: int
        :param start_time: 开始时间戳(秒)。
        :type start_time: int
        :param end_time: 结束时间戳(秒)。
        :type end_time: int
        :returns: GetPromoterProductShareStatsResponse 对象，包含 share_count、share_user_count、click_count、click_user_count。
        :rtype: GetPromoterProductShareStatsResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/getshop/api_getpromoterproductsharestats.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/promoteraction/getproductsharestats",
            json=GetPromoterProductShareStatsRequest(
                sharer_appid=sharer_app_id,
                product_id=product_id,
                start_time=start_time,
                end_time=end_time,
            ).to_payload(),
            result_processor=response_parser(GetPromoterProductShareStatsResponse),
        )
