"""微信小店分享员商家查询的数据模型."""

from typing import Optional, Union

from pydantic import Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
)
from .....core.models import StatusResponse as StatusResponse


class SellingPriceRangeFields(RequestFields, total=False):
    """商品售价筛选范围.

    Attributes:
        min: 最小值。
        max: 最大值。
    """

    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class MonthlySalesRangeFields(RequestFields, total=False):
    """月销量筛选范围.

    Attributes:
        min: 最小值。
        max: 最大值。
    """

    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class ServiceFeeRateRangeFields(RequestFields, total=False):
    """服务费率筛选范围.

    Attributes:
        min: 最小值。
        max: 最大值。
    """

    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class CommissionRateRangeFields(RequestFields, total=False):
    """佣金比例筛选范围.

    Attributes:
        min: 最小值。
        max: 最大值。
    """

    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class PromoteTimeRangeFields(RequestFields, total=False):
    """推广时间范围.

    Attributes:
        min: 最小值。
        max: 最大值。
    """

    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class ShopScoreRangeFields(RequestFields, total=False):
    """店铺评分筛选范围.

    Attributes:
        min: 最小值。
        max: 最大值。
    """

    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class GoodEvaluationRatioRangeFields(RequestFields, total=False):
    """好评率筛选范围.

    Attributes:
        min: 最小值。
        max: 最大值。
    """

    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class SpuItemConditionFields(RequestFields, total=False):
    """商品查询条件的字段.

    Attributes:
        selling_price_range: 售卖价区间，单位是分。
        monthly_sales_range: 月销量区间。
        flags: 标志位。
        service_fee_rate_range: 服务费率区间，以十万分之一为单位。
        commission_rate_range: 佣金比例区间，以十万分之一为单位。
        promote_time_range: 推广时间范围。
        shop_score_range: 店铺评分范围。
        good_evaluation_ratio_range: 好评率范围。
    """

    selling_price_range: Optional[SellingPriceRangeFields]
    monthly_sales_range: Optional[MonthlySalesRangeFields]
    flags: Optional[list[JSONValue]]
    service_fee_rate_range: Optional[ServiceFeeRateRangeFields]
    commission_rate_range: Optional[CommissionRateRangeFields]
    promote_time_range: Optional[PromoteTimeRangeFields]
    shop_score_range: Optional[ShopScoreRangeFields]
    good_evaluation_ratio_range: Optional[GoodEvaluationRatioRangeFields]


class CategoryFields(RequestFields, total=False):
    """商品类目查询条件的字段.

    Attributes:
        category_id: 类目 ID。
        category_name: 商品类目名称，可填空。
    """

    category_id: Optional[JSONNumber]
    category_name: Optional[str]


class GetProductPromotionLinkInfoResponse(BaseResponse):
    """获取推客对某个商品的推广短链的响应数据.

    Attributes:
        short_link: 推广短链。
        http_short_link: http短链，外部点击可跳转微信。
        product_id: 商品id。
        shop_app_id: 店铺appid。协议字段为 shop_appid。
    """

    short_link: Optional[str] = Field(None, description="推广短链")
    http_short_link: Optional[str] = Field(
        None, description="http短链，外部点击可跳转微信"
    )
    product_id: Optional[int] = Field(None, description="商品id")
    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="店铺appid"
    )


class GetProductPromotionQrCodeInfoResponse(BaseResponse):
    """获取推客对某个商品的推广二维码的响应数据.

    Attributes:
        qr_code_url: 推广二维码。协议字段为 qrcode_url。
    """

    qr_code_url: Optional[str] = Field(
        None, alias="qrcode_url", description="推广二维码"
    )


class GetPromoteProductDetailProductProductInfoDescInfo(BaseResponse):
    """商详信息.

    Attributes:
        imgs: 商品详情图片(最多20张)。
        desc: 商品详情文字。
    """

    imgs: Optional[list[str]] = Field(
        None, max_length=20, description="商品详情图片(最多20张)"
    )
    desc: Optional[str] = Field(None, description="商品详情文字")


class GetPromoteProductDetailProductProductInfoCats(BaseResponse):
    """类目信息条目.

    Attributes:
        cat_id: 类目id。
        cat_name: 类目名称。
    """

    cat_id: Optional[str] = Field(None, description="类目id")
    cat_name: Optional[str] = Field(None, description="类目名称")


class GetPromoteProductDetailProductProductInfoCatsV2(BaseResponse):
    """新类目树--类目信息条目.

    Attributes:
        cat_id: 类目id。
        cat_name: 类目名称。
    """

    cat_id: Optional[str] = Field(None, description="类目id")
    cat_name: Optional[str] = Field(None, description="类目名称")


class GetPromoteProductDetailProductProductInfoSkusSkuAttrs(BaseResponse):
    """商品规格属性条目.

    Attributes:
        attr_key: 属性键key（属性自定义用）。
        attr_value: 属性值value（属性自定义用）。
    """

    attr_key: Optional[str] = Field(None, description="属性键key（属性自定义用）")
    attr_value: Optional[str] = Field(None, description="属性值value（属性自定义用）")


class GetPromoteProductDetailProductProductInfoSkusSkuDeliverInfo(BaseResponse):
    """预售信息.

    Attributes:
        stock_type: sku库存情况。
        full_payment_presale_delivery_type: sku发货节点，该字段仅对stock_type=1有效。0:付款后n天发货，1:预售结束后n天发货。
        presale_begin_time: sku预售周期开始时间，秒级时间戳，该字段仅对delivery_type=1有效。
        presale_end_time: sku预售周期结束时间，秒级时间戳，该字段仅对delivery_type=1有效。
        full_payment_presale_delivery_time: sku发货时效。
    """

    stock_type: Optional[int] = Field(None, description="sku库存情况")
    full_payment_presale_delivery_type: Optional[int] = Field(
        None,
        description="sku发货节点，该字段仅对stock_type=1有效。0:付款后n天发货，1:预售结束后n天发货",
    )
    presale_begin_time: Optional[int] = Field(
        None,
        description="sku预售周期开始时间，秒级时间戳，该字段仅对delivery_type=1有效",
    )
    presale_end_time: Optional[int] = Field(
        None,
        description="sku预售周期结束时间，秒级时间戳，该字段仅对delivery_type=1有效",
    )
    full_payment_presale_delivery_time: Optional[int] = Field(
        None, description="sku发货时效"
    )


class GetPromoteProductDetailProductProductInfoSkus(BaseResponse):
    """sku信息条目.

    Attributes:
        sku_id: SKU 标识。
        thumb_img: sku小图。
        sale_price: 售卖价格，以分为单位。
        stock_num: sku库存。
        sku_attrs: 商品规格属性。
        sku_deliver_info: 预售信息。
        user_inclusive_price: 用户视角普惠价。
    """

    sku_id: Optional[str] = Field(None, description="skuID")
    thumb_img: Optional[str] = Field(None, description="sku小图")
    sale_price: Optional[int] = Field(None, description="售卖价格，以分为单位")
    stock_num: Optional[int] = Field(None, description="sku库存")
    sku_attrs: Optional[
        Union[
            GetPromoteProductDetailProductProductInfoSkusSkuAttrs,
            list[GetPromoteProductDetailProductProductInfoSkusSkuAttrs],
        ]
    ] = Field(None, description="商品规格属性")
    sku_deliver_info: Optional[
        GetPromoteProductDetailProductProductInfoSkusSkuDeliverInfo
    ] = Field(None, description="预售信息")
    user_inclusive_price: Optional[int] = Field(None, description="用户视角普惠价")


class GetPromoteProductDetailProductProductInfoExpressInfoAddressInfo(BaseResponse):
    """地址信息.

    Attributes:
        postal_code: 邮政编码。
        province_name: 省份名称。
        city_name: 城市名称。
        county_name: 区县名称。
    """

    postal_code: Optional[str] = Field(None, description="邮政编码")
    province_name: Optional[str] = Field(None, description="省份名称")
    city_name: Optional[str] = Field(None, description="城市名称")
    county_name: Optional[str] = Field(None, description="区县名称")


class GetPromoteProductDetailProductProductInfoExpressInfo(BaseResponse):
    """快递信息.

    Attributes:
        send_time: 发送时间。
        address_info: 地址信息。
        shipping_method: 配送方式。
    """

    send_time: Optional[str] = Field(None, description="发送时间")
    address_info: Optional[
        GetPromoteProductDetailProductProductInfoExpressInfoAddressInfo
    ] = Field(None, description="地址信息")
    shipping_method: Optional[str] = Field(None, description="配送方式")


class GetPromoteProductDetailProductProductInfoExtraService(BaseResponse):
    """附加服务的字段.

    Attributes:
        seven_day_return: 七天无理由退货服务。
        pay_after_use: 先用后付信息。
        freight_insurance: 运费险。
        fake_one_pay_three: 假一赔三服务。
        damage_guarantee: 破损保障服务。
    """

    seven_day_return: Optional[int] = Field(None, description="七天无理由退货服务")
    pay_after_use: Optional[int] = Field(None, description="先用后付信息")
    freight_insurance: Optional[int] = Field(None, description="运费险")
    fake_one_pay_three: Optional[int] = Field(None, description="假一赔三服务")
    damage_guarantee: Optional[int] = Field(None, description="破损保障服务")


class GetPromoteProductDetailProductProductInfoStatisticalData(BaseResponse):
    """统计数据.

    Attributes:
        good_ratio: 好评比例。
        sales_in_30_days: 近 30 天销量。
    """

    good_ratio: Optional[int] = Field(None, description="好评比例")
    sales_in_30_days: Optional[int] = Field(None, description="近 30 天销量")


class GetPromoteProductDetailProductProductInfo(BaseResponse):
    """商品信息.

    Attributes:
        title: 标题。
        sub_title: 副标题。
        head_imgs: 主图,多张,列表,最多9张,每张不超过2MB。
        desc_info: 商详信息。
        cats: 类目信息。
        cats_v2: 新类目树--类目信息。
        skus: sku信息。
        product_promotion_link: 用于在小程序跳转小店场景添加商品时传递跟佣信息。
        status: 商品的状态。
        express_info: 快递信息。
        extra_service: 附加服务。
        statistical_data: 统计数据。
    """

    title: Optional[str] = Field(None, description="标题")
    sub_title: Optional[str] = Field(None, description="副标题")
    head_imgs: Optional[list[str]] = Field(
        None, max_length=9, description="主图,多张,列表,最多9张,每张不超过2MB"
    )
    desc_info: Optional[GetPromoteProductDetailProductProductInfoDescInfo] = Field(
        None, description="商详信息"
    )
    cats: Optional[list[GetPromoteProductDetailProductProductInfoCats]] = Field(
        None, description="类目信息"
    )
    cats_v2: Optional[list[GetPromoteProductDetailProductProductInfoCatsV2]] = Field(
        None, description="新类目树--类目信息"
    )
    skus: Optional[list[GetPromoteProductDetailProductProductInfoSkus]] = Field(
        None, description="sku信息"
    )
    product_promotion_link: Optional[str] = Field(
        None, description="用于在小程序跳转小店场景添加商品时传递跟佣信息"
    )
    status: Optional[int] = Field(None, description="商品的状态")
    express_info: Optional[GetPromoteProductDetailProductProductInfoExpressInfo] = (
        Field(None, description="快递信息")
    )
    extra_service: Optional[GetPromoteProductDetailProductProductInfoExtraService] = (
        Field(None, description="附加服务")
    )
    statistical_data: Optional[
        GetPromoteProductDetailProductProductInfoStatisticalData
    ] = Field(None, description="统计数据")


class GetPromoteProductDetailProductCommissionInfoNormalCommissionInfo(BaseResponse):
    """普通佣金信息.

    Attributes:
        ratio: 普通佣金比例。
    """

    ratio: Optional[int] = Field(None, description="普通佣金比例")


class GetPromoteProductDetailProductCommissionInfo(BaseResponse):
    """佣金信息.

    Attributes:
        status: 商品带货状态。
        service_ratio: 服务费率[0, 1000000]。
        start_time: 时间戳，合作开始时间。
        end_time: 时间戳，合作结束时间。
        normal_commission_info: 普通佣金信息。
    """

    status: Optional[Union[str, int]] = Field(None, description="商品带货状态")
    service_ratio: Optional[JSONNumber] = Field(
        None, description="服务费率[0, 1000000]"
    )
    start_time: Optional[int] = Field(None, description="时间戳，合作开始时间")
    end_time: Optional[int] = Field(None, description="时间戳，合作结束时间")
    normal_commission_info: Optional[
        GetPromoteProductDetailProductCommissionInfoNormalCommissionInfo
    ] = Field(None, description="普通佣金信息")


class GetPromoteProductDetailProductHeadSupplierInfo(BaseResponse):
    """供货服务机构信息.

    Attributes:
        head_supplier_app_id: 商品所属供货机构appid。协议字段为 head_supplier_appid。
        name: 商品所属供货机构名称。
    """

    head_supplier_app_id: Optional[str] = Field(
        None, alias="head_supplier_appid", description="商品所属供货机构appid"
    )
    name: Optional[str] = Field(None, description="商品所属供货机构名称")


class GetPromoteProductDetailProduct(BaseResponse):
    """商品的字段.

    Attributes:
        product_info: 商品信息。
        commission_info: 佣金信息。
        head_supplier_info: 供货服务机构信息。
        shop_app_id: 小店 AppID。协议字段为 shop_appid。
        product_id: 商品标识。
        product_promotion_link: 商品推广链接。
    """

    product_info: Optional[GetPromoteProductDetailProductProductInfo] = Field(
        None, description="商品信息"
    )
    commission_info: Optional[GetPromoteProductDetailProductCommissionInfo] = Field(
        None, description="佣金信息"
    )
    head_supplier_info: Optional[GetPromoteProductDetailProductHeadSupplierInfo] = (
        Field(None, description="供货服务机构信息")
    )
    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="小店 AppID"
    )
    product_id: Optional[int] = Field(None, description="商品标识")
    product_promotion_link: Optional[str] = Field(None, description="商品推广链接")


class GetPromoteProductDetailCooperativeCoupons(BaseResponse):
    """合作优惠券条目.

    Attributes:
        coupon_id: 券的 id。
    """

    coupon_id: Optional[str] = Field(None, description="券的 id")


class GetPromoteProductDetailPublishCoupons(BaseResponse):
    """已发布的优惠券条目.

    Attributes:
        coupon_id: 券的 id。
    """

    coupon_id: Optional[str] = Field(None, description="券的 id")


class GetPromoteProductDetailResponse(BaseResponse):
    """获取可推广的商品详情的响应数据.

    Attributes:
        product: 商品。
        cooperative_coupons: 合作优惠券。
        publish_coupons: 已发布的优惠券。
    """

    product: Optional[GetPromoteProductDetailProduct] = Field(None, description="商品")
    cooperative_coupons: Optional[list[GetPromoteProductDetailCooperativeCoupons]] = (
        Field(None, description="合作优惠券")
    )
    publish_coupons: Optional[list[GetPromoteProductDetailPublishCoupons]] = Field(
        None, description="已发布的优惠券"
    )


class GetPromoteProductListProductList(BaseResponse):
    """商品条目.

    Attributes:
        product_id: 商品 id。
        shop_app_id: 商品所属店铺 appid。协议字段为 shop_appid。
        head_supplier_app_id: 商品所属供货机构appid。协议字段为 head_supplier_appid。
    """

    product_id: Optional[Union[str, int]] = Field(None, description="商品 id")
    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="商品所属店铺 appid"
    )
    head_supplier_app_id: Optional[str] = Field(
        None, alias="head_supplier_appid", description="商品所属供货机构appid"
    )


class GetPromoteProductListResponse(BaseResponse):
    """获取可推广的商品id列表的响应数据.

    Attributes:
        product_list: 商品列表。
        next_key: 分页参数。
    """

    product_list: Optional[list[GetPromoteProductListProductList]] = Field(
        None, description="商品列表"
    )
    next_key: Optional[str] = Field(None, description="分页参数")


class GetPromoterSingleProductPromotionInfoResponse(BaseResponse):
    """获取某个推客某个商品的内嵌商品卡片product_promotion_link的响应数据.

    Attributes:
        product_promotion_link: 内嵌商品卡片的推广参数。
    """

    product_promotion_link: Optional[str] = Field(
        None, description="内嵌商品卡片的推广参数"
    )


class GetSharerProductCommissionInfoResponse(BaseResponse):
    """获取推客的某个商品的推广分佣比例的响应数据.

    Attributes:
        commission_ratio: 分佣比例，范围为【100000 - 900000】，代表【10%-90%】。
        is_set: 是否设置了这个商品的佣金率。
    """

    commission_ratio: Optional[JSONNumber] = Field(
        None, description="分佣比例，范围为【100000 - 900000】，代表【10%-90%】"
    )
    is_set: Optional[bool] = Field(None, description="是否设置了这个商品的佣金率")


class GetPromoterProductShareStatsResponse(BaseResponse):
    """获取商品推广统计数据的响应数据.

    Attributes:
        share_count: 转发人次。
        share_user_count: 转发人数（同一用户算一次）。
        click_count: 点击人次。
        click_user_count: 点击人数（同一用户算一次）。
    """

    share_count: Optional[int] = Field(None, description="转发人次")
    share_user_count: Optional[int] = Field(
        None, description="转发人数（同一用户算一次）"
    )
    click_count: Optional[int] = Field(None, description="点击人次")
    click_user_count: Optional[int] = Field(
        None, description="点击人数（同一用户算一次）"
    )


class GetProductPromotionLinkInfoRequest(BaseRequest):
    """获取推客对某个商品的推广短链的请求参数.

    Attributes:
        sharer_app_id: 推客 appid，和sharer_openid二选一。协议字段为 sharer_appid。
        sharer_open_id: 推客在小程序中的openid。协议字段为 sharer_openid。
        product_id: 商品 id，如果使用该参数，需要传入shop_appid。
        shop_app_id: 商品所属店铺 appid。协议字段为 shop_appid。
        product_short_link: 商品短链，和 product_id 二选一。
        head_supplier_app_id: 商品所属供货机构appid。协议字段为 head_supplier_appid。
    """

    sharer_app_id: Optional[str] = Field(
        None, alias="sharer_appid", description="推客 appid，和sharer_openid二选一。"
    )
    sharer_open_id: Optional[str] = Field(
        None, alias="sharer_openid", description="推客在小程序中的openid。"
    )
    product_id: Optional[int] = Field(
        None, description="商品 id，如果使用该参数，需要传入shop_appid。"
    )
    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="商品所属店铺 appid。"
    )
    product_short_link: Optional[str] = Field(
        None, description="商品短链，和 product_id 二选一。"
    )
    head_supplier_app_id: Optional[str] = Field(
        None, alias="head_supplier_appid", description="商品所属供货机构appid。"
    )


class GetProductPromotionQrCodeInfoRequest(BaseRequest):
    """获取推客对某个商品的推广二维码的请求参数.

    Attributes:
        sharer_app_id: 推客 appid，和sharer_openid二选一。协议字段为 sharer_appid。
        sharer_open_id: 推客在小程序中的openid。协议字段为 sharer_openid。
        product_id: 商品 id，如果使用该参数，需要传入shop_appid。
        shop_app_id: 商品所属店铺 appid。协议字段为 shop_appid。
        product_short_link: 商品短链，和 product_id 二选一。
        head_supplier_app_id: 商品所属供货机构appid。协议字段为 head_supplier_appid。
    """

    sharer_app_id: Optional[str] = Field(
        None, alias="sharer_appid", description="推客 appid，和sharer_openid二选一。"
    )
    sharer_open_id: Optional[str] = Field(
        None, alias="sharer_openid", description="推客在小程序中的openid。"
    )
    product_id: Optional[int] = Field(
        None, description="商品 id，如果使用该参数，需要传入shop_appid。"
    )
    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="商品所属店铺 appid。"
    )
    product_short_link: Optional[str] = Field(
        None, description="商品短链，和 product_id 二选一。"
    )
    head_supplier_app_id: Optional[str] = Field(
        None, alias="head_supplier_appid", description="商品所属供货机构appid。"
    )


class GetPromoteProductDetailRequest(BaseRequest):
    """获取可推广的商品详情的请求参数.

    Attributes:
        shop_app_id: 店铺 AppID。协议字段为 shop_appid。
        plan_type: 合作计划类型。
        product_id: 商品 ID。
        get_available_coupon: 是否同时查询可用优惠券。
        head_supplier_app_id: 带货机构的 AppID。协议字段为 head_supplier_appid。
        custom_token: 调用方携带的自定义标识。
    """

    shop_app_id: str = Field(alias="shop_appid", description="店铺 AppID。")
    plan_type: int = Field(description="合作计划类型。")
    product_id: int = Field(description="商品 ID。")
    get_available_coupon: Optional[bool] = Field(
        None, description="是否同时查询可用优惠券。"
    )
    head_supplier_app_id: Optional[str] = Field(
        None, alias="head_supplier_appid", description="带货机构的 AppID。"
    )
    custom_token: Optional[str] = Field(None, description="调用方携带的自定义标识。")


class GetPromoteProductListRequest(BaseRequest):
    """获取可推广的商品id列表的请求参数.

    Attributes:
        shop_app_id: 查询某个店铺下的推广商品。协议字段为 shop_appid。
        plan_type: 商品的计划类型 1：定向计划 2：公开计划 3: 机构定向计划 4: 机构普通计划。
        spu_item_condition: 商品查询条件。
        category: 商品类目查询条件（定向计划不支持）。
        keyword: 搜索关键词。
        page_size: 一页获取多少个商品，最大 20。
        next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        from_head_supplier_app_id: 来源机构筛选，当商品是机构公开或定向时有效。协议字段为 from_head_supplier_appid。
    """

    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="查询某个店铺下的推广商品。"
    )
    plan_type: Optional[int] = Field(
        None,
        description="商品的计划类型 1：定向计划 2：公开计划 3: 机构定向计划 4: 机构普通计划。",
    )
    spu_item_condition: Optional[RequestObject[SpuItemConditionFields]] = Field(
        None, description="商品查询条件。"
    )
    category: Optional[RequestObject[CategoryFields]] = Field(
        None, description="商品类目查询条件（定向计划不支持）。"
    )
    keyword: Optional[str] = Field(None, description="搜索关键词。")
    page_size: Optional[int] = Field(
        None, le=20, description="一页获取多少个商品，最大 20。"
    )
    next_key: Optional[str] = Field(
        None, description="分页参数，第一页为空，后面返回前面一页返回的数据。"
    )
    from_head_supplier_app_id: Optional[str] = Field(
        None,
        alias="from_head_supplier_appid",
        description="来源机构筛选，当商品是机构公开或定向时有效。",
    )


class GetPromoterSingleProductPromotionInfoRequest(BaseRequest):
    """获取某个推客某个商品的内嵌商品卡片product_promotion_link的请求参数.

    Attributes:
        sharer_app_id: 推客 appid，和sharer_openid二选一。协议字段为 sharer_appid。
        sharer_open_id: 推客在小程序中的openid。协议字段为 sharer_openid。
        product_id: 商品 id，如果使用该参数，需要传入shop_appid。
        shop_app_id: 商品所属店铺 appid。协议字段为 shop_appid。
        product_short_link: 商品短链，和 product_id 二选一。
        head_supplier_app_id: 商品所属供货机构appid。协议字段为 head_supplier_appid。
        custom_token: 自定义关联参数，最多 128 个字符。商品卡分享直接成交时，订单详情会带回该值。
    """

    sharer_app_id: Optional[str] = Field(
        None, alias="sharer_appid", description="推客 appid，和sharer_openid二选一。"
    )
    sharer_open_id: Optional[str] = Field(
        None, alias="sharer_openid", description="推客在小程序中的openid。"
    )
    product_id: Optional[int] = Field(
        None, description="商品 id，如果使用该参数，需要传入shop_appid。"
    )
    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="商品所属店铺 appid。"
    )
    product_short_link: Optional[str] = Field(
        None, description="商品短链，和 product_id 二选一。"
    )
    head_supplier_app_id: Optional[str] = Field(
        None, alias="head_supplier_appid", description="商品所属供货机构appid。"
    )
    custom_token: Optional[str] = Field(
        None,
        max_length=128,
        description="自定义关联参数，最多 128 个字符。商品卡分享直接成交时，订单详情会带回该值。",
    )


class GetSharerProductCommissionInfoRequest(BaseRequest):
    """获取推客的某个商品的推广分佣比例的请求参数.

    Attributes:
        sharer_app_id: 推客在微信电商平台注册的身份标识。协议字段为 sharer_appid。
        product_id: 要设置的商品 id。
    """

    sharer_app_id: str = Field(
        alias="sharer_appid", description="推客在微信电商平台注册的身份标识。"
    )
    product_id: int = Field(description="要设置的商品 id。")


class SetSharerProductCommissionInfoRequest(BaseRequest):
    """设置推客的单个商品的分佣比例信息的请求参数.

    Attributes:
        sharer_app_id: 推客在微信电商平台注册的身份标识。协议字段为 sharer_appid。
        commission_ratio: 平台分佣时的分佣比例，范围为【100000 - 1000000】，代表【10%-100%】。
        product_id: 要设置的商品 id。
    """

    sharer_app_id: str = Field(
        alias="sharer_appid", description="推客在微信电商平台注册的身份标识。"
    )
    commission_ratio: str = Field(
        pattern=r"^0*(?:[1-9][0-9]{5}|1000000)$",
        description="平台分佣时的分佣比例，范围为【100000 - 1000000】，代表【10%-100%】。",
    )
    product_id: int = Field(description="要设置的商品 id。")


class GetPromoterProductShareStatsRequest(BaseRequest):
    """获取商品推广统计数据的请求参数.

    Attributes:
        sharer_app_id: 推客appid。协议字段为 sharer_appid。
        product_id: 商品ID。
        start_time: 开始时间戳(秒)。
        end_time: 结束时间戳(秒)。
    """

    sharer_app_id: str = Field(alias="sharer_appid", description="推客appid。")
    product_id: int = Field(description="商品ID。")
    start_time: int = Field(description="开始时间戳(秒)。")
    end_time: int = Field(description="结束时间戳(秒)。")
