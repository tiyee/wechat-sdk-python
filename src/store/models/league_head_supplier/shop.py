from typing import Optional, Union

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class FilterFields(RequestFields, total=False):
    product_id: Optional[JSONNumber]
    product_name: Optional[str]
    appid: Optional[str]


class GetProductDetailItemProductInfoDescInfo(BaseResponse):
    imgs: Optional[list[JSONValue]] = Field(
        None, max_length=20, description="商品详情图片(最多20张)"
    )
    desc: Optional[str] = Field(None, description="商品详情文字")


class GetProductDetailItemProductInfoSkusSkuAttrs(BaseResponse):
    attr_key: Optional[str] = Field(None, description="属性键key（属性自定义用）")
    attr_value: Optional[str] = Field(None, description="属性值value（属性自定义用）")


class GetProductDetailItemProductInfoSkusSkuDeliverInfo(BaseResponse):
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


class GetProductDetailItemProductInfoSkus(BaseResponse):
    sku_id: Optional[int] = Field(None, description="skuID")
    thumb_img: Optional[str] = Field(None, description="sku小图")
    sale_price: Optional[int] = Field(None, description="售卖价格，以分为单位")
    stock_num: Optional[int] = Field(None, description="sku库存")
    sku_attrs: Optional[list[GetProductDetailItemProductInfoSkusSkuAttrs]] = Field(
        None, description="商品规格属性"
    )
    sku_deliver_info: Optional[GetProductDetailItemProductInfoSkusSkuDeliverInfo] = (
        Field(None, description="预售信息")
    )
    user_inclusive_price: Optional[int] = Field(None, description="用户视角普惠价")


class GetProductDetailItemProductInfoCatsV2(BaseResponse):
    cat_id: Optional[int] = Field(None, description="类目id")
    cat_name: Optional[str] = Field(None, description="类目名称")


class GetProductDetailItemProductInfoExtraService(BaseResponse):
    seven_day_return: Optional[JSONNumber] = Field(
        None,
        description="是否支持七天无理由退货，0-不支持七天无理由，1-支持七天无理由，2-支持七天无理由(定制商品除外)，3-支持七天无理由(使用后不支持)",
    )
    pay_after_use: Optional[JSONNumber] = Field(
        None, description="先用后付，0-不支持先用后付，1-支持先用后付"
    )
    freight_insurance: Optional[JSONNumber] = Field(
        None, description="是否支持运费险，0-不支持运费险，1-支持运费险"
    )
    damage_guarantee: Optional[JSONNumber] = Field(
        None, description="是否支持假一赔三，0-不支持假一赔三，1-支持假一赔三"
    )
    fake_one_pay_three: Optional[JSONNumber] = Field(
        None, description="是否支持坏损包退，0-不支持坏损包退，1-支持坏损包退"
    )
    exchange_support: Optional[JSONNumber] = Field(
        None, description="支持换货, 0-不支持, 1-支持"
    )
    buy_with_confidence: Optional[JSONNumber] = Field(
        None, description="放心买, 0-不满足, 1-满足"
    )
    deliver_after_check: Optional[JSONNumber] = Field(
        None, description="先检后发, 0-不满足, 1-满足"
    )


class GetProductDetailItemProductInfoProductSpringFestivalDeliveryConfigDeliveryTimeList(
    BaseResponse
):
    start_time: Optional[int] = Field(None, description="开始时间戳")
    end_time: Optional[int] = Field(None, description="结束时间戳")


class GetProductDetailItemProductInfoProductSpringFestivalDeliveryConfig(BaseResponse):
    delivery_time_list: Optional[
        list[
            GetProductDetailItemProductInfoProductSpringFestivalDeliveryConfigDeliveryTimeList
        ]
    ] = Field(None, description="春节可发货时段（为空则春节不发货）")
    predict_delivery_time: Optional[int] = Field(
        None, description="春节打烊期间延迟到该时间发货"
    )
    send_time_hours: Optional[int] = Field(
        None, description="发货时效（小时，仅春节可发货时段有效）"
    )
    unaffected_by_new_year: Optional[bool] = Field(
        None,
        alias="unaffected_by_newyear",
        description="是否不受春节影响的商品，比如预售、虚拟、定制商品等",
    )


class GetProductDetailItemProductInfoFreightInfoAddressInfo(BaseResponse):
    postal_code: Optional[str] = Field(None, description="邮编")
    province_name: Optional[str] = Field(
        None, description="国标收货地址第一级地址，可调用获取地址编码获取"
    )
    city_name: Optional[str] = Field(
        None,
        description='国标收货地址第二级地址，如果是直辖市，请填区，比如"浦东新区"，可调用获取地址编码获取',
    )
    county_name: Optional[str] = Field(
        None, description="国标收货地址第三级地址，可调用获取地址编码获取"
    )
    detail_info: Optional[str] = Field(None, description="详细收货地址信息")
    national_code: Optional[str] = Field(None, description="收货地址国家码")


class GetProductDetailItemProductInfoFreightInfoConditionFreeDetailListAddressInfos(
    BaseResponse
):
    postal_code: Optional[str] = Field(None, description="邮编")
    province_name: Optional[str] = Field(
        None, description="国标收货地址第一级地址，可调用获取地址编码获取"
    )
    city_name: Optional[str] = Field(
        None,
        description='国标收货地址第二级地址，如果是直辖市，请填区，比如"浦东新区"，可调用获取地址编码获取',
    )
    county_name: Optional[str] = Field(
        None, description="国标收货地址第三级地址，可调用获取地址编码获取"
    )
    detail_info: Optional[str] = Field(None, description="详细收货地址信息")
    national_code: Optional[str] = Field(None, description="收货地址国家码")


class GetProductDetailItemProductInfoFreightInfoConditionFreeDetailList(BaseResponse):
    address_infos: Optional[
        list[
            GetProductDetailItemProductInfoFreightInfoConditionFreeDetailListAddressInfos
        ]
    ] = Field(None, description="支持的地址列表")
    min_piece: Optional[JSONNumber] = Field(None, description="最低件数")
    min_weight: Optional[JSONNumber] = Field(
        None, description="最低重量，单位千克，订单商品总质量小于一千克，算作一千克"
    )
    min_amount: Optional[JSONNumber] = Field(None, description="最低金额，单位（分）")
    valuation_flag: Optional[JSONNumber] = Field(
        None, description="计费方式对应的选项是否已设置"
    )
    amount_flag: Optional[JSONNumber] = Field(None, description="金额是否设置")


class GetProductDetailItemProductInfoFreightInfoFreightCalcMethodList(BaseResponse):
    address_infos: Optional[
        list[
            GetProductDetailItemProductInfoFreightInfoConditionFreeDetailListAddressInfos
        ]
    ] = Field(None, description="支持的地址列表")
    is_default: Optional[bool] = Field(None, description="是否默认运费")
    delivery_id: Optional[str] = Field(None, description="快递公司")
    first_val_amount: Optional[int] = Field(None, description="首段运费需要满足的数量")
    first_price: Optional[int] = Field(None, description="首段运费的金额")
    second_val_amount: Optional[int] = Field(None, description="续费的数量")
    second_price: Optional[int] = Field(None, description="续费的金额")


class GetProductDetailItemProductInfoFreightInfoNotSendArea(BaseResponse):
    postal_code: Optional[str] = Field(None, description="邮编")
    province_name: Optional[str] = Field(
        None, description="国标收货地址第一级地址，可调用获取地址编码获取"
    )
    city_name: Optional[str] = Field(
        None,
        description='国标收货地址第二级地址，如果是直辖市，请填区，比如"浦东新区"，可调用获取地址编码获取',
    )
    county_name: Optional[str] = Field(
        None, description="国标收货地址第三级地址，可调用获取地址编码获取"
    )
    detail_info: Optional[str] = Field(None, description="详细收货地址信息")
    national_code: Optional[str] = Field(None, description="收货地址国家码")


class GetProductDetailItemProductInfoFreightInfo(BaseResponse):
    send_time: Optional[str] = Field(None, description="发货时间期限详情")
    valuation_type: Optional[int] = Field(None, description="计费类型")
    address_info: Optional[GetProductDetailItemProductInfoFreightInfoAddressInfo] = (
        Field(None, description="发货地址")
    )
    shipping_method: Optional[JSONNumber] = Field(None, description="计费方式")
    condition_free_detail_list: Optional[
        list[GetProductDetailItemProductInfoFreightInfoConditionFreeDetailList]
    ] = Field(None, description="条件包邮详情")
    freight_calc_method_list: Optional[
        list[GetProductDetailItemProductInfoFreightInfoFreightCalcMethodList]
    ] = Field(None, description="具体计费方法，默认运费，指定地区运费等")
    not_send_area: Optional[
        list[GetProductDetailItemProductInfoFreightInfoNotSendArea]
    ] = Field(None, description="不发货区域")


class GetProductDetailItemProductInfoHeadVideoInfo(BaseResponse):
    video_url: Optional[str] = Field(None, description="视频url")


class GetProductDetailItemProductInfo(BaseResponse):
    title: Optional[str] = Field(None, description="标题")
    sub_title: Optional[str] = Field(None, description="副标题")
    head_imgs: Optional[list[JSONValue]] = Field(
        None, max_length=9, description="主图,多张,列表,最多9张,每张不超过2MB"
    )
    desc_info: Optional[GetProductDetailItemProductInfoDescInfo] = Field(
        None, description="商详信息"
    )
    skus: Optional[list[GetProductDetailItemProductInfoSkus]] = Field(
        None, description="sku信息"
    )
    cats_v2: Optional[list[GetProductDetailItemProductInfoCatsV2]] = Field(
        None, description="新类目树--类目信息"
    )
    status: Optional[int] = Field(
        None, description="商品状态：5-上架销售中，其他值为非正常状态"
    )
    monthly_sales_range: Optional[JSONNumber] = Field(
        None, description="近30天销量范围：0-销量在0~10"
    )
    extra_service: Optional[GetProductDetailItemProductInfoExtraService] = Field(
        None, description="服务保障信息"
    )
    product_spring_festival_delivery_config: Optional[
        GetProductDetailItemProductInfoProductSpringFestivalDeliveryConfig
    ] = Field(None, description="春节不打烊信息")
    freight_info: Optional[GetProductDetailItemProductInfoFreightInfo] = Field(
        None, description="物流信息"
    )
    has_qualification: Optional[bool] = Field(None, description="是否有单品资质")
    is_hot_brand: Optional[bool] = Field(
        None, description="已废弃，请看is_brand_good字段"
    )
    short_title: Optional[str] = Field(None, description="商品短标题")
    head_video_info: Optional[list[GetProductDetailItemProductInfoHeadVideoInfo]] = (
        Field(None, description="商品视频")
    )
    good_evaluation_ratio: Optional[JSONNumber] = Field(
        None, description="好评率，范围0-100000"
    )
    is_brand_good: Optional[bool] = Field(None, description="品牌好物")


class GetProductDetailItemShop(BaseResponse):
    name: Optional[str] = Field(None, description="店铺名称")
    score: Optional[JSONNumber] = Field(None, description="店铺评分，如463")
    icon: Optional[str] = Field(None, description="店铺图标")


class GetProductDetailItem(BaseResponse):
    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="所属小店appid"
    )
    product_id: Optional[int] = Field(None, description="商品id")
    product_info: Optional[GetProductDetailItemProductInfo] = Field(
        None, description="商品信息"
    )
    shop: Optional[GetProductDetailItemShop] = Field(None, description="店铺信息")


class GetProductDetailProductProductInfoDescInfo(BaseResponse):
    imgs: Optional[list[str]] = Field(None, description="图片列表")
    desc: Optional[str] = Field(None, description="说明")


class GetProductDetailProductProductInfoCatsV2(BaseResponse):
    cat_id: Optional[str] = Field(None, description="类目标识")


class GetProductDetailProductProductInfoExpressInfoAddressInfo(BaseResponse):
    postal_code: Optional[str] = Field(None, description="邮政编码")
    province_name: Optional[str] = Field(None, description="省份名称")
    city_name: Optional[str] = Field(None, description="城市名称")
    county_name: Optional[str] = Field(None, description="区县名称")


class GetProductDetailProductProductInfoExpressInfo(BaseResponse):
    send_time: Optional[str] = Field(None, description="发送时间")
    address_info: Optional[GetProductDetailProductProductInfoExpressInfoAddressInfo] = (
        Field(None, description="地址信息")
    )
    shipping_method: Optional[str] = Field(None, description="配送方式")


class GetProductDetailProductProductInfoExtraService(BaseResponse):
    seven_day_return: Optional[int] = Field(None, description="七天无理由退货服务")
    pay_after_use: Optional[int] = Field(None, description="先用后付信息")
    freight_insurance: Optional[int] = Field(None, description="运费险")
    fake_one_pay_three: Optional[int] = Field(None, description="假一赔三服务")
    damage_guarantee: Optional[int] = Field(None, description="破损保障服务")


class GetProductDetailProductProductInfoStatisticalData(BaseResponse):
    good_ratio: Optional[int] = Field(None, description="好评比例")
    sales_in_30_days: Optional[int] = Field(None, description="近 30 天销量")


class GetProductDetailProductProductInfoSkus(BaseResponse):
    sku_id: Optional[str] = Field(None, description="商品规格标识")
    thumb_img: Optional[str] = Field(None, description="缩略图")
    sale_price: Optional[int] = Field(None, description="销售价")
    stock_num: Optional[int] = Field(None, description="库存数量")
    sku_attrs: Optional[list[GetProductDetailItemProductInfoSkusSkuAttrs]] = Field(
        None, description="商品规格属性"
    )


class GetProductDetailProductProductInfo(BaseResponse):
    title: Optional[str] = Field(None, description="标题")
    sub_title: Optional[str] = Field(None, description="副标题")
    head_imgs: Optional[list[str]] = Field(None, description="商品主图列表")
    desc_info: Optional[GetProductDetailProductProductInfoDescInfo] = Field(
        None, description="描述信息"
    )
    cats_v2: Optional[list[GetProductDetailProductProductInfoCatsV2]] = Field(
        None, description="商品类目信息"
    )
    express_info: Optional[GetProductDetailProductProductInfoExpressInfo] = Field(
        None, description="快递信息"
    )
    extra_service: Optional[GetProductDetailProductProductInfoExtraService] = Field(
        None, description="附加服务"
    )
    statistical_data: Optional[GetProductDetailProductProductInfoStatisticalData] = (
        Field(None, description="统计数据")
    )
    skus: Optional[list[GetProductDetailProductProductInfoSkus]] = Field(
        None, description="商品规格列表"
    )


class GetProductDetailProductShop(BaseResponse):
    name: Optional[str] = Field(None, description="店铺名称")
    score: Optional[int] = Field(None, description="评分")
    icon: Optional[str] = Field(None, description="图标")


class GetProductDetailProduct(BaseResponse):
    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="小店 AppID"
    )
    product_id: Optional[int] = Field(None, description="商品标识")
    product_info: Optional[GetProductDetailProductProductInfo] = Field(
        None, description="商品信息"
    )
    shop: Optional[GetProductDetailProductShop] = Field(None, description="店铺信息")


class GetProductDetailResponse(BaseResponse):
    item: Optional[GetProductDetailItem] = Field(None, description="商品详情")
    product: Optional[GetProductDetailProduct] = Field(None, description="商品")


class GetSubscribeProductSubscribeInfoList(BaseResponse):
    product_id: Optional[int] = Field(None, description="商品id")
    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="店铺AppID"
    )


class GetSubscribeProductResponse(BaseResponse):
    subscribe_info_list: Optional[
        Union[
            list[GetSubscribeProductSubscribeInfoList],
            GetSubscribeProductSubscribeInfoList,
        ]
    ] = Field(None, description="订阅的商品信息列表")
    total_num: Optional[int] = Field(None, description="符合条件的记录总数")
    next_key: Optional[str] = Field(None, description="翻页参数")
    has_more: Optional[Union[bool, str]] = Field(None, description="是否还有下一页")


class LeagueGetProductActivityInfoProductActivityList(BaseResponse):
    product_id: Optional[int] = Field(None, description="商品标识")
    sku_id: Optional[int] = Field(None, description="商品规格标识")
    activity_price: Optional[int] = Field(None, description="活动价（单位：分）")
    platform_subsidy: Optional[int] = Field(
        None, description="平台补贴金额（单位：分）"
    )
    platform_subsidy_cnt: Optional[JSONNumber] = Field(None, description="平台补贴件数")
    activity_sub_type: Optional[int] = Field(
        None, description="目前仅支持“3 品牌日 4通用货补”，其他活动类型不返回"
    )
    activity_end_time: Optional[int] = Field(None, description="活动结束时间")
    activity_name: Optional[str] = Field(None, description="活动名称")
    stock_mode: Optional[JSONNumber] = Field(
        None, description="0 活动库存 1 商品自营库存"
    )
    stock_number: Optional[JSONNumber] = Field(None, description="库存")


class LeagueGetProductActivityInfoResponse(BaseResponse):
    has_activity: Optional[bool] = Field(None, description="是否有活动")
    product_activity_list: Optional[
        list[LeagueGetProductActivityInfoProductActivityList]
    ] = Field(None, description="商品活动信息列表")


class GetProductDetailRequest(BaseRequest):
    shop_app_id: str = Field(alias="shop_appid", description="机构商品 所属小店appid。")
    product_id: int = Field(description="商品id。")


class GetSubscribeProductRequest(BaseRequest):
    filter: Optional[RequestObject[FilterFields]] = Field(
        None, description="筛选条件。"
    )
    page_size: int = Field(le=1000, description="每页数量(不超过1000)。")
    next_key: Optional[str] = Field(
        None, description="翻页参数，从第二页开始传，来源于上一页的返回值。"
    )
    need_total_num: Optional[bool] = Field(
        None, description="否需要返回符合条件的记录总数。"
    )


class SubscribeProductRequest(BaseRequest):
    product_id: int = Field(description="要订阅的商品ID。")


class UnsubscribeProductRequest(BaseRequest):
    product_id: int = Field(description="要取消订阅的商品ID。")


class LeagueGetProductActivityInfoRequest(BaseRequest):
    product_id: int = Field(description="商品ID，必填。")
    shop_app_id: str = Field(alias="shop_appid", description="所属小店appid，必填。")
