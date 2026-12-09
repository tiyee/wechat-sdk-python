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
    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class MonthlySalesRangeFields(RequestFields, total=False):
    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class ServiceFeeRateRangeFields(RequestFields, total=False):
    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class CommissionRateRangeFields(RequestFields, total=False):
    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class PromoteTimeRangeFields(RequestFields, total=False):
    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class ShopScoreRangeFields(RequestFields, total=False):
    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class GoodEvaluationRatioRangeFields(RequestFields, total=False):
    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class SpuItemConditionFields(RequestFields, total=False):
    selling_price_range: Optional[SellingPriceRangeFields]
    monthly_sales_range: Optional[MonthlySalesRangeFields]
    flags: Optional[list[JSONValue]]
    service_fee_rate_range: Optional[ServiceFeeRateRangeFields]
    commission_rate_range: Optional[CommissionRateRangeFields]
    promote_time_range: Optional[PromoteTimeRangeFields]
    shop_score_range: Optional[ShopScoreRangeFields]
    good_evaluation_ratio_range: Optional[GoodEvaluationRatioRangeFields]


class CategoryFields(RequestFields, total=False):
    category_id: Optional[JSONNumber]
    category_name: Optional[str]


class GetProductPromotionLinkInfoResponse(BaseResponse):
    short_link: Optional[str] = Field(None, description="推广短链")
    http_short_link: Optional[str] = Field(
        None, description="http短链，外部点击可跳转微信"
    )
    product_id: Optional[int] = Field(None, description="商品id")
    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="店铺appid"
    )


class GetProductPromotionQrCodeInfoResponse(BaseResponse):
    qr_code_url: Optional[str] = Field(
        None, alias="qrcode_url", description="推广二维码"
    )


class GetPromoteProductDetailProductProductInfoDescInfo(BaseResponse):
    imgs: Optional[list[str]] = Field(
        None, max_length=20, description="商品详情图片(最多20张)"
    )
    desc: Optional[str] = Field(None, description="商品详情文字")


class GetPromoteProductDetailProductProductInfoCats(BaseResponse):
    cat_id: Optional[str] = Field(None, description="类目id")
    cat_name: Optional[str] = Field(None, description="类目名称")


class GetPromoteProductDetailProductProductInfoCatsV2(BaseResponse):
    cat_id: Optional[str] = Field(None, description="类目id")
    cat_name: Optional[str] = Field(None, description="类目名称")


class GetPromoteProductDetailProductProductInfoSkusSkuAttrs(BaseResponse):
    attr_key: Optional[str] = Field(None, description="属性键key（属性自定义用）")
    attr_value: Optional[str] = Field(None, description="属性值value（属性自定义用）")


class GetPromoteProductDetailProductProductInfoSkusSkuDeliverInfo(BaseResponse):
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
    postal_code: Optional[str] = Field(None, description="邮政编码")
    province_name: Optional[str] = Field(None, description="省份名称")
    city_name: Optional[str] = Field(None, description="城市名称")
    county_name: Optional[str] = Field(None, description="区县名称")


class GetPromoteProductDetailProductProductInfoExpressInfo(BaseResponse):
    send_time: Optional[str] = Field(None, description="发送时间")
    address_info: Optional[
        GetPromoteProductDetailProductProductInfoExpressInfoAddressInfo
    ] = Field(None, description="地址信息")
    shipping_method: Optional[str] = Field(None, description="配送方式")


class GetPromoteProductDetailProductProductInfoExtraService(BaseResponse):
    seven_day_return: Optional[int] = Field(None, description="七天无理由退货服务")
    pay_after_use: Optional[int] = Field(None, description="先用后付信息")
    freight_insurance: Optional[int] = Field(None, description="运费险")
    fake_one_pay_three: Optional[int] = Field(None, description="假一赔三服务")
    damage_guarantee: Optional[int] = Field(None, description="破损保障服务")


class GetPromoteProductDetailProductProductInfoStatisticalData(BaseResponse):
    good_ratio: Optional[int] = Field(None, description="好评比例")
    sales_in_30_days: Optional[int] = Field(None, description="近 30 天销量")


class GetPromoteProductDetailProductProductInfo(BaseResponse):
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
    ratio: Optional[int] = Field(None, description="普通佣金比例")


class GetPromoteProductDetailProductCommissionInfo(BaseResponse):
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
    head_supplier_app_id: Optional[str] = Field(
        None, alias="head_supplier_appid", description="商品所属供货机构appid"
    )
    name: Optional[str] = Field(None, description="商品所属供货机构名称")


class GetPromoteProductDetailProduct(BaseResponse):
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
    coupon_id: Optional[str] = Field(None, description="券的 id")


class GetPromoteProductDetailPublishCoupons(BaseResponse):
    coupon_id: Optional[str] = Field(None, description="券的 id")


class GetPromoteProductDetailResponse(BaseResponse):
    product: Optional[GetPromoteProductDetailProduct] = Field(None, description="商品")
    cooperative_coupons: Optional[list[GetPromoteProductDetailCooperativeCoupons]] = (
        Field(None, description="合作优惠券")
    )
    publish_coupons: Optional[list[GetPromoteProductDetailPublishCoupons]] = Field(
        None, description="已发布的优惠券"
    )


class GetPromoteProductListProductList(BaseResponse):
    product_id: Optional[Union[str, int]] = Field(None, description="商品 id")
    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="商品所属店铺 appid"
    )
    head_supplier_app_id: Optional[str] = Field(
        None, alias="head_supplier_appid", description="商品所属供货机构appid"
    )


class GetPromoteProductListResponse(BaseResponse):
    product_list: Optional[list[GetPromoteProductListProductList]] = Field(
        None, description="商品列表"
    )
    next_key: Optional[str] = Field(None, description="分页参数")


class GetPromoterSingleProductPromotionInfoResponse(BaseResponse):
    product_promotion_link: Optional[str] = Field(
        None, description="内嵌商品卡片的推广参数"
    )


class GetSharerProductCommissionInfoResponse(BaseResponse):
    commission_ratio: Optional[JSONNumber] = Field(
        None, description="分佣比例，范围为【100000 - 900000】，代表【10%-90%】"
    )
    is_set: Optional[bool] = Field(None, description="是否设置了这个商品的佣金率")


class GetPromoterProductShareStatsResponse(BaseResponse):
    share_count: Optional[int] = Field(None, description="转发人次")
    share_user_count: Optional[int] = Field(
        None, description="转发人数（同一用户算一次）"
    )
    click_count: Optional[int] = Field(None, description="点击人次")
    click_user_count: Optional[int] = Field(
        None, description="点击人数（同一用户算一次）"
    )


class GetProductPromotionLinkInfoRequest(BaseRequest):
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
    sharer_app_id: str = Field(
        alias="sharer_appid", description="推客在微信电商平台注册的身份标识。"
    )
    product_id: int = Field(description="要设置的商品 id。")


class SetSharerProductCommissionInfoRequest(BaseRequest):
    sharer_app_id: str = Field(
        alias="sharer_appid", description="推客在微信电商平台注册的身份标识。"
    )
    commission_ratio: str = Field(
        pattern=r"^0*(?:[1-9][0-9]{5}|1000000)$",
        description="平台分佣时的分佣比例，范围为【100000 - 1000000】，代表【10%-100%】。",
    )
    product_id: int = Field(description="要设置的商品 id。")


class GetPromoterProductShareStatsRequest(BaseRequest):
    sharer_app_id: str = Field(alias="sharer_appid", description="推客appid。")
    product_id: int = Field(description="商品ID。")
    start_time: int = Field(description="开始时间戳(秒)。")
    end_time: int = Field(description="结束时间戳(秒)。")
