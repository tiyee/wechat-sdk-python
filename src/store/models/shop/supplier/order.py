from typing import List, Optional, Union

from pydantic import Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from .....core.models import StatusResponse as StatusResponse


class DropshipProductListFields(RequestFields, total=False):
    spu_id: Optional[str]
    sku_id: Optional[str]
    product_cnt: Optional[JSONNumber]


class CreateTimeRangeFields(RequestFields, total=False):
    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]


class PageInfoFields(RequestFields, total=False):
    offset: Optional[JSONNumber]
    limit: Optional[JSONNumber]
    next_key: Optional[str]


class UpdateTimeRangeFields(RequestFields, total=False):
    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]


class OrderCreateTimeRangeFields(RequestFields, total=False):
    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]


class SearchConditionFields(RequestFields, total=False):
    order_id: Optional[JSONNumber]
    supplier_appid: Optional[str]
    status: Optional[JSONNumber]
    create_time_range: Optional[CreateTimeRangeFields]
    waybill_id: Optional[str]
    order_create_time_range: Optional[OrderCreateTimeRangeFields]
    product_code: Optional[str]
    spu_name: Optional[str]
    supplier_appname: Optional[str]
    merchant_notes: Optional[str]
    update_time_range: Optional[UpdateTimeRangeFields]


class DropShipGetDropShipOrderDropShipOrderDetailProductInfosSkuDeliverInfo(
    BaseResponse
):
    stock_type: Optional[int] = Field(
        None, description="商品发货类型：0：现货，1：全款预售"
    )
    predict_delivery_time: Optional[int] = Field(
        None, description="预计发货时间(stock_type=1时返回该字段)"
    )
    full_payment_presale_delivery_type: Optional[int] = Field(
        None, description="预售类型(stock_type=1时返回该字段)"
    )


class DropShipGetDropShipOrderDropShipOrderDetailProductInfosDropShipInfo(BaseResponse):
    ds_order_id: Optional[int] = Field(None, description="代发单号")
    delivery_status: Optional[int] = Field(None, description="发货状态")
    after_sale_status: Optional[int] = Field(
        None, alias="aftersale_status", description="售后状态，1：售后中"
    )
    cancel_time: Optional[int] = Field(None, description="取消时间，秒级时间戳")
    cancel_scene: Optional[JSONNumber] = Field(
        None, description="取消原因，1：售后，2：商家取消代发"
    )
    preshipment_change_sku_state: Optional[JSONNumber] = Field(
        None, description="换货申请状态， 3：等待商家处理"
    )


class DropShipGetDropShipOrderDropShipOrderDetailProductInfosSkuAttrs(BaseResponse):
    attr_key: Optional[str] = Field(None, description="属性名")
    attr_value: Optional[str] = Field(None, description="属性值")


class DropShipGetDropShipOrderDropShipOrderDetailProductInfosExtraService(BaseResponse):
    seven_day_return: Optional[int] = Field(None, description="七天无理由退货服务")
    freight_insurance: Optional[int] = Field(None, description="运费险")


class DropShipGetDropShipOrderDropShipOrderDetailProductInfosVoucherList(BaseResponse):
    voucher_code: Optional[str] = Field(None, description="券码")
    sku_id: Optional[int] = Field(None, description="商品规格标识")
    time_index: Optional[int] = Field(None, description="时间序号")
    voucher_type: Optional[int] = Field(None, description="券类型")
    voucher_buy_amount: Optional[int] = Field(None, description="购券金额")


class DropShipGetDropShipOrderDropShipOrderDetailProductInfosOrderProductCouponInfoList(
    BaseResponse
):
    user_coupon_id: Optional[str] = Field(None, description="用户券标识")
    coupon_type: Optional[int] = Field(None, description="优惠券类型")
    discounted_price: Optional[int] = Field(None, description="优惠金额")
    coupon_id: Optional[str] = Field(None, description="优惠券标识")


class DropShipGetDropShipOrderDropShipOrderDetailProductInfosPackageSkuList(
    BaseResponse
):
    sku_id: Optional[int] = Field(None, description="商品规格标识")
    product_id: Optional[int] = Field(None, description="商品标识")
    pack_num: Optional[int] = Field(None, description="包裹数量")
    sale_price: Optional[int] = Field(None, description="销售价")
    real_price: Optional[int] = Field(None, description="实际价格")


class DropShipGetDropShipOrderDropShipOrderDetailProductInfosChangeSkuInfo(
    BaseResponse
):
    preshipment_change_sku_state: Optional[int] = Field(
        None, description="发货前换规格状态"
    )
    old_sku_id: Optional[int] = Field(None, description="更换前的商品规格标识")
    new_sku_id: Optional[int] = Field(None, description="更换后的商品规格标识")
    ddl_time_stamp: Optional[int] = Field(None, description="截止时间戳")


class DropShipGetDropShipOrderDropShipOrderDetailProductInfosFreeGiftInfoMainProductList(
    BaseResponse
):
    gift_cnt: Optional[int] = Field(None, description="赠品数量")
    task_id: Optional[int] = Field(None, description="任务标识")
    product_id: Optional[int] = Field(None, description="商品标识")
    sku_id: Optional[int] = Field(None, description="商品规格标识")


class DropShipGetDropShipOrderDropShipOrderDetailProductInfosFreeGiftInfo(BaseResponse):
    main_product_list: Optional[
        DropShipGetDropShipOrderDropShipOrderDetailProductInfosFreeGiftInfoMainProductList
    ] = Field(None, description="主商品列表")


class DropShipGetDropShipOrderDropShipOrderDetailProductInfos(BaseResponse):
    product_id: Optional[int] = Field(None, description="商品spuid")
    sku_id: Optional[int] = Field(None, description="商品skuid")
    thumb_img: Optional[str] = Field(None, description="sku小图")
    sku_cnt: Optional[int] = Field(None, description="sku数量")
    title: Optional[str] = Field(None, description="商品标题")
    sku_code: Optional[str] = Field(None, description="商品编码")
    out_product_id: Optional[str] = Field(None, description="商品外部spuid")
    out_sku_id: Optional[str] = Field(None, description="商品外部skuid")
    out_warehouse_id: Optional[str] = Field(None, description="区域库存id")
    sku_deliver_info: Optional[
        DropShipGetDropShipOrderDropShipOrderDetailProductInfosSkuDeliverInfo
    ] = Field(None, description="商品发货信息")
    delivery_deadline: Optional[JSONNumber] = Field(
        None, description="商品发货时效，超时此时间未发货即为发货超时"
    )
    is_free_gift: Optional[JSONNumber] = Field(
        None, description="是否赠品，非必填，赠品商品返回，1:是赠品"
    )
    product_unique_id: Optional[str] = Field(
        None,
        description="商品常量编号，订单内商品唯一标识，下单后不会发生变化，可用于判断商品是否更换款式",
    )
    dropship_info: Optional[
        DropShipGetDropShipOrderDropShipOrderDetailProductInfosDropShipInfo
    ] = Field(None, description="代发相关信息")
    sale_price: Optional[int] = Field(None, description="销售价")
    on_after_sale_sku_cnt: Optional[int] = Field(
        None, alias="on_aftersale_sku_cnt", description="售后处理中的商品件数"
    )
    finish_after_sale_sku_cnt: Optional[int] = Field(
        None, alias="finish_aftersale_sku_cnt", description="已完成售后的商品件数"
    )
    market_price: Optional[int] = Field(None, description="市场价")
    sku_attrs: Optional[
        DropShipGetDropShipOrderDropShipOrderDetailProductInfosSkuAttrs
    ] = Field(None, description="商品规格属性")
    real_price: Optional[int] = Field(None, description="实际价格")
    is_discounted: Optional[bool] = Field(None, description="是否有优惠")
    estimate_price: Optional[int] = Field(None, description="预估价格")
    is_change_price: Optional[bool] = Field(None, description="是否已改价")
    change_price: Optional[int] = Field(None, description="改价金额")
    extra_service: Optional[
        DropShipGetDropShipOrderDropShipOrderDetailProductInfosExtraService
    ] = Field(None, description="附加服务")
    use_deduction: Optional[bool] = Field(None, description="是否使用抵扣")
    deduction_price: Optional[int] = Field(None, description="抵扣金额")
    voucher_list: Optional[
        DropShipGetDropShipOrderDropShipOrderDetailProductInfosVoucherList
    ] = Field(None, description="优惠券列表")
    order_product_coupon_info_list: Optional[
        DropShipGetDropShipOrderDropShipOrderDetailProductInfosOrderProductCouponInfoList
    ] = Field(None, description="订单商品的优惠券明细")
    voucher_product_type: Optional[int] = Field(None, description="券商品类型")
    package_sku_list: Optional[
        DropShipGetDropShipOrderDropShipOrderDetailProductInfosPackageSkuList
    ] = Field(None, description="包裹内的商品规格列表")
    merchant_discounted_price: Optional[int] = Field(None, description="商户优惠金额")
    platform_discounted_price: Optional[int] = Field(None, description="平台优惠金额")
    finder_discounted_price: Optional[int] = Field(None, description="视频号优惠金额")
    vip_discounted_price: Optional[int] = Field(None, description="会员优惠金额")
    change_sku_info: Optional[
        DropShipGetDropShipOrderDropShipOrderDetailProductInfosChangeSkuInfo
    ] = Field(None, description="更换商品规格的信息")
    free_gift_info: Optional[
        DropShipGetDropShipOrderDropShipOrderDetailProductInfosFreeGiftInfo
    ] = Field(None, description="赠品信息")
    bulk_buy_discounted_price: Optional[int] = Field(
        None, alias="bulkbuy_discounted_price", description="团购优惠金额"
    )
    national_subsidy_discounted_price: Optional[int] = Field(
        None, description="国补优惠金额"
    )


class DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoAddressInfoTelNumberExtInfo(
    BaseResponse
):
    real_tel_number: Optional[str] = Field(None, description="脱敏手机号")
    virtual_tel_number: Optional[str] = Field(None, description="完整的虚拟号码")
    get_virtual_tel_cnt: Optional[int] = Field(None, description="主动兑换虚拟号码次数")
    virtual_tel_expire_time: Optional[int] = Field(
        None, description="主动兑换的虚拟号码过期时间"
    )
    has_delay_times: Optional[int] = Field(None, description="已延期次数")


class DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoAddressInfo(BaseResponse):
    user_name: Optional[str] = Field(None, description="收货人姓名")
    postal_code: Optional[str] = Field(None, description="邮编")
    province_name: Optional[str] = Field(None, description="省份")
    city_name: Optional[str] = Field(None, description="城市")
    county_name: Optional[str] = Field(None, description="区")
    detail_info: Optional[str] = Field(None, description="详细地址")
    national_code: Optional[str] = Field(None, description="国家码，已废弃，请勿使用")
    tel_number: Optional[str] = Field(None, description="联系方式")
    house_number: Optional[str] = Field(None, description="门牌号码")
    virtual_order_tel_number: Optional[str] = Field(
        None, description="虚拟发货订单联系方式(deliver_method=1时返回)"
    )
    tel_number_ext_info: Optional[
        DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoAddressInfoTelNumberExtInfo
    ] = Field(None, description="额外的联系方式信息（虚拟号码相关）")
    use_tel_number: Optional[JSONNumber] = Field(
        None, description="0：不使用虚拟号码，1：使用虚拟号码"
    )
    hash_code: Optional[str] = Field(
        None, description="标识当前店铺下一个唯一的用户收货地址"
    )


class DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoDeliveryProductInfoProductInfos(
    BaseResponse
):
    product_id: Optional[int] = Field(None, description="商品spuid")
    sku_id: Optional[int] = Field(None, description="商品skuid")
    product_cnt: Optional[int] = Field(None, description="商品数量")


class DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoDeliveryProductInfoDeliveryAddress(
    BaseResponse
):
    user_name: Optional[str] = Field(None, description="收货人姓名")
    postal_code: Optional[str] = Field(None, description="邮编")
    province_name: Optional[str] = Field(None, description="省份")
    city_name: Optional[str] = Field(None, description="城市")
    county_name: Optional[str] = Field(None, description="区")
    detail_info: Optional[str] = Field(None, description="详细地址")
    national_code: Optional[str] = Field(None, description="国家码，已废弃，请勿使用")
    tel_number: Optional[str] = Field(None, description="联系方式")
    house_number: Optional[str] = Field(None, description="门牌号码")
    virtual_order_tel_number: Optional[str] = Field(
        None, description="虚拟发货订单联系方式(deliver_method=1时返回)"
    )
    tel_number_ext_info: Optional[
        DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoAddressInfoTelNumberExtInfo
    ] = Field(None, description="额外的联系方式信息（虚拟号码相关）")
    use_tel_number: Optional[JSONNumber] = Field(
        None, description="0：不使用虚拟号码，1：使用虚拟号码"
    )
    hash_code: Optional[str] = Field(
        None, description="标识当前店铺下一个唯一的用户收货地址"
    )


class DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoDeliveryProductInfo(
    BaseResponse
):
    waybill_id: Optional[str] = Field(None, description="快递单号")
    delivery_id: Optional[str] = Field(None, description="快递公司编码")
    product_infos: Optional[
        Union[
            list[
                DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoDeliveryProductInfoProductInfos
            ],
            DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoDeliveryProductInfoProductInfos,
        ]
    ] = Field(None, description="包裹中商品信息")
    delivery_name: Optional[str] = Field(None, description="快递公司名称")
    delivery_time: Optional[int] = Field(None, description="发货时间，秒级时间戳")
    deliver_type: Optional[int] = Field(None, description="配送方式")
    delivery_address: Optional[
        DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoDeliveryProductInfoDeliveryAddress
    ] = Field(None, description="发货地址")


class DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoAddressUnderReview(
    BaseResponse
):
    user_name: Optional[str] = Field(None, description="用户名称")
    postal_code: Optional[str] = Field(None, description="邮政编码")
    province_name: Optional[str] = Field(None, description="省份名称")
    city_name: Optional[str] = Field(None, description="城市名称")
    county_name: Optional[str] = Field(None, description="区县名称")
    detail_info: Optional[str] = Field(None, description="详细信息")
    national_code: Optional[str] = Field(None, description="地址对应的行政区划代码")
    tel_number: Optional[str] = Field(None, description="联系电话")
    house_number: Optional[str] = Field(None, description="门牌号")
    virtual_order_tel_number: Optional[str] = Field(
        None, description="虚拟订单联系电话"
    )
    tel_number_ext_info: Optional[
        DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoAddressInfoTelNumberExtInfo
    ] = Field(None, description="电话号码附加信息")
    use_tel_number: Optional[int] = Field(None, description="使用的电话号码")
    hash_code: Optional[str] = Field(None, description="哈希值")


class DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoRechargeInfoRelatedNodeList(
    BaseResponse
):
    level: Optional[int] = Field(None, description="等级")
    node_id: Optional[str] = Field(None, description="节点标识")
    node_name: Optional[str] = Field(None, description="节点名称")


class DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoRechargeInfo(BaseResponse):
    account_no: Optional[str] = Field(None, description="账户号码")
    account_type: Optional[str] = Field(None, description="账户类型")
    wx_open_id: Optional[str] = Field(
        None, alias="wx_openid", description="用户的微信 OpenID"
    )
    related_node_list: Optional[
        DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoRechargeInfoRelatedNodeList
    ] = Field(None, description="关联节点列表")
    platform_type: Optional[int] = Field(None, description="平台类型")
    query_account_type: Optional[int] = Field(None, description="查询账号类型")
    query_acount_no: Optional[str] = Field(None, description="查询账号")
    nick_name: Optional[str] = Field(None, description="昵称")


class DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoQualityInspectInfo(
    BaseResponse
):
    inspect_status: Optional[int] = Field(None, description="检验状态")


class DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfo(BaseResponse):
    address_info: Optional[
        DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoAddressInfo
    ] = Field(None, description="地址信息")
    delivery_product_info: Optional[
        Union[
            list[
                DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoDeliveryProductInfo
            ],
            DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoDeliveryProductInfo,
        ]
    ] = Field(None, description="发货物流信息")
    ship_done_time: Optional[int] = Field(None, description="发货完成时间，秒级时间戳")
    deliver_method: Optional[JSONNumber] = Field(
        None,
        description="订单发货方式，0：普通物流，1/3：虚拟发货，由商品的同名字段决定",
    )
    address_under_review: Optional[
        DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoAddressUnderReview
    ] = Field(None, description="审核中的地址")
    address_apply_time: Optional[int] = Field(None, description="地址变更申请时间")
    recharge_info: Optional[
        DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoRechargeInfo
    ] = Field(None, description="充值信息")
    e_waybill_order_code: Optional[str] = Field(
        None, alias="ewaybill_order_code", description="电子面单号"
    )
    quality_inspect_type: Optional[int] = Field(None, description="质检类型")
    quality_inspect_info: Optional[
        DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoQualityInspectInfo
    ] = Field(None, description="质检信息")
    dropship_flag: Optional[int] = Field(None, description="是否代发货")


class DropShipGetDropShipOrderDropShipOrderDetailExtInfo(BaseResponse):
    customer_notes: Optional[str] = Field(None, description="用户备注")
    merchant_notes: Optional[str] = Field(None, description="商家备注")
    present_notes: Optional[str] = Field(None, description="礼物备注")
    confirm_receipt_time: Optional[int] = Field(None, description="确认收货时间")
    finder_id: Optional[str] = Field(None, description="视频号标识")
    live_id: Optional[str] = Field(None, description="直播标识")
    order_scene: Optional[int] = Field(None, description="下单场景")
    vip_order_session_id: Optional[str] = Field(None, description="会员订单会话标识")
    commission_handling_progress: Optional[int] = Field(
        None, description="佣金处理进度"
    )


class DropShipGetDropShipOrderDropShipOrderDetailGreetingCardInfo(BaseResponse):
    giver_name: Optional[str] = Field(None, description="贺卡落款，用户选填")
    receiver_name: Optional[str] = Field(None, description="贺卡称谓，用户选填")
    greeting_message: Optional[str] = Field(None, description="贺卡内容，用户必填")


class DropShipGetDropShipOrderDropShipOrderDetailCustomInfo(BaseResponse):
    custom_img_url: Optional[str] = Field(
        None, description="定制图片，custom_type=2时返回"
    )
    custom_word: Optional[str] = Field(
        None, description="定制文字，custom_type=1时返回"
    )
    custom_type: Optional[int] = Field(None, description="定制类型")
    custom_preview_img_url: Optional[str] = Field(
        None, description="定制预览图片，开启了定制预览时返回"
    )


class DropShipGetDropShipOrderDropShipOrderDetail(BaseResponse):
    product_infos: Optional[
        Union[
            list[DropShipGetDropShipOrderDropShipOrderDetailProductInfos],
            DropShipGetDropShipOrderDropShipOrderDetailProductInfos,
        ]
    ] = Field(None, description="商品信息")
    delivery_info: Optional[DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfo] = (
        Field(None, description="发货信息")
    )
    ext_info: Optional[DropShipGetDropShipOrderDropShipOrderDetailExtInfo] = Field(
        None, description="扩展信息"
    )
    greeting_card_info: Optional[
        DropShipGetDropShipOrderDropShipOrderDetailGreetingCardInfo
    ] = Field(None, description="需代写的商品贺卡信息")
    custom_info: Optional[DropShipGetDropShipOrderDropShipOrderDetailCustomInfo] = (
        Field(None, description="商品定制信息")
    )


class DropShipGetDropShipOrder(BaseResponse):
    ds_order_id: Optional[int] = Field(None, description="代发单号")
    create_time: Optional[int] = Field(None, description="秒级时间戳")
    update_time: Optional[int] = Field(None, description="秒级时间戳")
    status: Optional[int] = Field(None, description="代发单状态")
    supplier_app_id: Optional[str] = Field(
        None, alias="supplier_appid", description="供货商appid"
    )
    supplier_name: Optional[str] = Field(None, description="供货商名称")
    order_id: Optional[int] = Field(None, description="关联订单号")
    dropship_order_detail: Optional[DropShipGetDropShipOrderDropShipOrderDetail] = (
        Field(None, description="代发单详情")
    )
    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="小店 AppID"
    )
    shop_name: Optional[str] = Field(None, description="店铺名称")


class DropShipGetResponse(BaseResponse):
    dropship_order: Optional[DropShipGetDropShipOrder] = Field(
        None, description="代发单结构"
    )


class DropShipListNextPage(BaseResponse):
    offset: Optional[int] = Field(None, description="游标，从0开始")
    limit: Optional[int] = Field(None, description="分页大小，<= 100")
    next_key: Optional[str] = Field(
        None,
        description="分页标识，代替offset，分页性能更优（首页传空，后续用resp返回的next_page设置）",
    )


class DropShipListResponse(BaseResponse):
    ds_order_id_list: Optional[list[str]] = Field(None, description="代发单号列表")
    next_page: Optional[DropShipListNextPage] = Field(
        None, description="分页参数，下一页请求返回"
    )
    total: Optional[int] = Field(None, description="总数")
    has_more: Optional[bool] = Field(None, description="是否还有下一页, true:有下一页")


class DropShipSearchNextPage(BaseResponse):
    offset: Optional[int] = Field(None, description="游标，从0开始")
    limit: Optional[int] = Field(None, description="分页大小，<= 100")


class DropShipSearchResponse(BaseResponse):
    ds_order_id_list: Optional[list[str]] = Field(None, description="代发单号列表")
    next_page: Optional[DropShipSearchNextPage] = Field(
        None, description="分页参数，下一页请求返回"
    )
    total: Optional[int] = Field(None, description="总数")
    has_more: Optional[bool] = Field(None, description="是否还有下一页, true:有下一页")


class DropshipAssignRequest(BaseRequest):
    order_id: str = Field(description="订单号。")
    supplier_app_id: str = Field(alias="supplier_appid", description="供货商appid。")
    dropship_product_list: List[RequestObject[DropshipProductListFields]] = Field(
        description="代发商品信息。"
    )


class DropshipCancelRequest(BaseRequest):
    order_id: str = Field(description="订单号。")
    ds_order_id: str = Field(description="代发单号。")
    dropship_product_list: List[RequestObject[DropshipProductListFields]] = Field(
        description="代发商品信息。"
    )


class DropShipGetRequest(BaseRequest):
    ds_order_id: str = Field(description="代发单号。")


class DropShipListRequest(BaseRequest):
    order_id: Optional[int] = Field(
        None, description="订单号，非必填，可根据订单号反查代发单。"
    )
    supplier_app_id: Optional[str] = Field(
        None, alias="supplier_appid", description="供货商appid。"
    )
    status: Optional[int] = Field(None, description="代发单状态。")
    create_time_range: Optional[RequestObject[CreateTimeRangeFields]] = Field(
        None, description="代发单创建时间范围。"
    )
    page_info: Optional[RequestObject[PageInfoFields]] = Field(
        None, description="分页参数，上一页请求返回。"
    )
    update_time_range: Optional[RequestObject[UpdateTimeRangeFields]] = Field(
        None, description="代发单更新时间范围。"
    )


class DropShipSearchRequest(BaseRequest):
    search_condition: RequestObject[SearchConditionFields] = Field(
        description="搜索条件。"
    )
    page_info: Optional[RequestObject[PageInfoFields]] = Field(
        None, description="分页参数，上一页请求返回。"
    )
