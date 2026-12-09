from typing import Annotated, List, Optional, Union

from pydantic import BeforeValidator, Field, model_validator
from typing_extensions import Required

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
    check_timestamp_span,
)
from ....core.models import StatusResponse as StatusResponse
from ._shared import (
    GetOrderOrderOrderDetailGreetingCardInfo,
    GetOrderOrderOrderDetailProductInfosCustomInfo,
    GetOrderOrderOrderDetailProductInfosSkuAttrs,
    GetOrderOrderOrderDetailProductInfosSkuDeliverInfo,
    PullShopUserBookingListNextPage,
)


class SearchConditionFields(RequestFields, total=False):
    title: Optional[str]
    sku_code: Optional[str]
    user_name: Optional[str]
    tel_number: Optional[str]
    order_id: Optional[JSONNumber]
    merchant_notes: Optional[str]
    customer_notes: Optional[str]
    tel_number_last4: Optional[str]
    address_under_review: Optional[bool]
    present_order_id: Optional[str]


class ChangeOrderInfosFields(RequestFields, total=False):
    product_id: Optional[JSONNumber]
    sku_id: Optional[JSONNumber]
    change_price: Optional[JSONNumber]


class UserAddressFields(RequestFields, total=False):
    user_name: Optional[str]
    postal_code: Optional[str]
    province_name: Optional[str]
    city_name: Optional[str]
    county_name: Optional[str]
    detail_info: Optional[str]
    national_code: Optional[str]
    tel_number: Optional[str]
    house_number: Optional[str]
    virtual_order_tel_number: Optional[str]


class ProductInfosFields(RequestFields, total=False):
    product_id: Optional[str]
    sku_id: Optional[str]
    product_cnt: Optional[JSONNumber]


class DeliveryListFields(RequestFields, total=False):
    deliver_type: Optional[JSONNumber]
    delivery_id: Optional[str]
    waybill_id: Optional[str]
    product_infos: Optional[list[ProductInfosFields]]


class OldFields(RequestFields, total=False):
    delivery_id: Optional[str]
    waybill_id: Optional[str]
    product_infos: Optional[list[ProductInfosFields]]


class NewFields(RequestFields, total=False):
    delivery_id: Optional[str]
    waybill_id: Optional[str]
    product_infos: Optional[list[ProductInfosFields]]


class ChangeInfosFields(RequestFields, total=False):
    old: Optional[OldFields]
    new: Optional[NewFields]


class AuditItemsFields(RequestFields, total=False):
    item_name: Optional[str]
    item_value: Optional[str]


class TimeRangeOrderCreateFields(RequestFields, total=False):
    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]


class TimeRangeBookingPredictFields(RequestFields, total=False):
    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]


class ItemListFields(RequestFields, total=False):
    product_id: Optional[str]
    sku_id: Optional[str]
    item_unique_id: Optional[str]
    blind_box_item_id: Optional[str]


class BookingPageInfo(RequestFields, total=False):
    limit: Annotated[Optional[int], Field(default=20, le=100)]


class GetOrderListResponse(BaseResponse):
    order_id_list: Optional[list[str]] = Field(None, description="订单号列表")
    next_key: Optional[str] = Field(None, description="分页参数，下一页请求返回")
    has_more: Optional[bool] = Field(
        None, description="bool 是否还有下一页，true:有下一页"
    )


class GetOrderOrderOrderDetailProductInfosExtraService(BaseResponse):
    seven_day_return: Optional[JSONNumber] = Field(
        None, description="7天无理由：0：不支持，1：支持"
    )
    freight_insurance: Optional[JSONNumber] = Field(
        None, description="商家运费险：0：不支持，1：支持"
    )


class GetOrderOrderOrderDetailProductInfosLogisticsServiceFaceActivationImages(
    BaseResponse
):
    image_url: Optional[str] = Field(None, description="核验图片URL")
    image_type: Optional[int] = Field(
        None,
        description="图片类型：0-未知，1-家电产品照片，2-家电产品外包装照片，3-家电产品与外包装同框照片，4-3C商品SN/IMEI码照片，5-激活界面照片",
    )
    image_create_time: Optional[int] = Field(
        None, description="图片创建时间，秒级时间戳"
    )


class GetOrderOrderOrderDetailProductInfosLogisticsServiceFaceActivation(BaseResponse):
    is_open: Optional[JSONNumber] = Field(
        None, description="是否开启当面激活服务：0-未开启，1-已开启"
    )
    collect_standard_id: Optional[int] = Field(
        None, description="信息采集标准ID，is_open=1时有效，0表示未配置"
    )
    sn_code: Optional[str] = Field(None, description="发货SN码")
    imei1: Optional[str] = Field(None, description="发货IMEI1码")
    imei2: Optional[str] = Field(None, description="发货IMEI2码")
    activation_status: Optional[int] = Field(
        None,
        description="激活状态，is_open=1时返回：0-未知（查询异常或无法确定），1-待激活（尚未查询到核验照片），2-已激活（已查询到核验照片）",
    )
    check_status: Optional[int] = Field(
        None, description="核验结果：0-核验未通过，1-核验通过"
    )
    images: Optional[
        list[GetOrderOrderOrderDetailProductInfosLogisticsServiceFaceActivationImages]
    ] = Field(None, description="核验图片列表，有可用核验图片时返回")


class GetOrderOrderOrderDetailProductInfosLogisticsService(BaseResponse):
    face_activation: Optional[
        GetOrderOrderOrderDetailProductInfosLogisticsServiceFaceActivation
    ] = Field(None, description="当面激活服务信息")


class GetOrderOrderOrderDetailProductInfosVoucherList(BaseResponse):
    voucher_code: Optional[str] = Field(None, description="团购优惠券码")
    time_index: Optional[int] = Field(None, description="次序号标识")
    voucher_type: Optional[int] = Field(None, description="券类型")
    voucher_buy_amount: Optional[JSONNumber] = Field(
        None,
        description="券的售卖价格（分），如果有平台补贴，即为用户实际支付金额加上平台补贴金额",
    )


class GetOrderOrderOrderDetailProductInfosOrderProductCouponInfoList(BaseResponse):
    user_coupon_id: Optional[str] = Field(None, description="用户优惠券id")
    coupon_type: Optional[int] = Field(None, description="优惠券类型")
    discounted_price: Optional[int] = Field(
        None, description="优惠金额，单位为分，该张优惠券、抵扣该商品的金额"
    )
    coupon_id: Optional[str] = Field(None, description="优惠券id")


class GetOrderOrderOrderDetailProductInfosChangeSkuInfo(BaseResponse):
    preshipment_change_sku_state: Optional[JSONNumber] = Field(
        None,
        description="发货前更换sku状态。3：等待商家处理，4：商家审核通过，5：商家拒绝，6：用户主动取消，7：超时默认拒绝",
    )
    old_sku_id: Optional[int] = Field(None, description="原sku_id")
    new_sku_id: Optional[int] = Field(None, description="用户申请更换的sku_id")
    ddl_time_stamp: Optional[int] = Field(
        None,
        description='商家处理请求的最后时间，只有当前换款请求处于"等待商家处理"才有值',
    )


class GetOrderOrderOrderDetailProductInfosFreeGiftInfoMainProductList(BaseResponse):
    gift_cnt: Optional[int] = Field(None, description="赠品数量")
    task_id: Optional[int] = Field(None, description="活动id")
    product_id: Optional[int] = Field(None, description="商品id")
    sku_id: Optional[int] = Field(None, description="主品sku_id")


class GetOrderOrderOrderDetailProductInfosFreeGiftInfo(BaseResponse):
    main_product_list: Optional[
        list[GetOrderOrderOrderDetailProductInfosFreeGiftInfoMainProductList]
    ] = Field(None, description="赠品对应的主品信息")


class GetOrderOrderOrderDetailProductInfosDropShipInfo(BaseResponse):
    ds_order_id: Optional[int] = Field(None, description="代发单号")


class GetOrderOrderOrderDetailProductInfosSupplyOrderProductInfo(BaseResponse):
    supply_order_id: Optional[int] = Field(None, description="供货单号")


class GetOrderOrderOrderDetailProductInfosAcceptChangeSkuInfo(BaseResponse):
    change_sku: Optional[JSONNumber] = Field(
        None, description="收礼是否更换sku，1表示收礼进行了更换"
    )
    old_sku_id: Optional[int] = Field(
        None, description="change_sku=1展示，表示旧sku_id"
    )
    receiver_choose_sku: Optional[JSONNumber] = Field(
        None, description="收礼者是否拉起过选一款半屏，1表示拉起过"
    )


class GetOrderOrderOrderDetailProductInfosOrderProductItemListBlindBoxInfo(
    BaseResponse
):
    blind_box_series_id: Optional[str] = Field(None, description="盲盒系列id")
    out_series_id: Optional[str] = Field(None, description="盲盒系列外部id")
    blind_box_item_id: Optional[str] = Field(None, description="盲盒款式id")
    title: Optional[str] = Field(None, description="盲盒款式标题")
    img_url: Optional[str] = Field(None, description="盲盒款式图片链接")
    unwrap_time: Optional[int] = Field(None, description="拆盒时间")


class GetOrderOrderOrderDetailProductInfosOrderProductItemList(BaseResponse):
    item_unique_id: Optional[str] = Field(
        None,
        description="订单中某件商品的常量编号，订单内每一件商品的唯一标识，下单后不会发生变化",
    )
    blind_box_info: Optional[
        GetOrderOrderOrderDetailProductInfosOrderProductItemListBlindBoxInfo
    ] = Field(None, description="潮玩拆盒信息")


class GetOrderOrderOrderDetailProductInfosVoucherProductInfo(BaseResponse):
    need_appointment: Optional[JSONNumber] = Field(None, description="是否需要预约")


class GetOrderOrderOrderDetailProductInfos(BaseResponse):
    product_id: Optional[int] = Field(None, description="商品id")
    sku_id: Optional[int] = Field(None, description="商品skuid")
    thumb_img: Optional[str] = Field(None, description="sku小图")
    sale_price: Optional[int] = Field(None, description="售卖单价，单位为分")
    sku_cnt: Optional[int] = Field(None, description="sku数量")
    title: Optional[str] = Field(None, description="商品标题")
    on_after_sale_sku_cnt: Optional[int] = Field(
        None, alias="on_aftersale_sku_cnt", description="正在售后/退款流程中的 sku 数量"
    )
    finish_after_sale_sku_cnt: Optional[int] = Field(
        None, alias="finish_aftersale_sku_cnt", description="完成售后/退款的 sku 数量"
    )
    sku_code: Optional[str] = Field(None, description="sku编码（商家自定义编码）")
    market_price: Optional[int] = Field(None, description="市场单价，单位为分")
    sku_attrs: Optional[list[GetOrderOrderOrderDetailProductInfosSkuAttrs]] = Field(
        None, description="sku属性"
    )
    real_price: Optional[int] = Field(
        None, description="sku实付总价，取estimate_price和change_price中较小值"
    )
    out_product_id: Optional[str] = Field(None, description="商品外部spuid")
    out_sku_id: Optional[str] = Field(None, description="商品外部skuid")
    is_discounted: Optional[bool] = Field(
        None, description="是否有商家优惠金额，非必填，默认为false"
    )
    estimate_price: Optional[int] = Field(
        None, description="使用所有优惠后sku总价，非必填，有优惠金额时必填"
    )
    is_change_price: Optional[bool] = Field(
        None, description="是否修改过价格，非必填，默认为false"
    )
    change_price: Optional[int] = Field(
        None, description="改价后sku总价，非必填，is_change_price为true时有值"
    )
    out_warehouse_id: Optional[str] = Field(None, description="区域库存id")
    sku_deliver_info: Optional[GetOrderOrderOrderDetailProductInfosSkuDeliverInfo] = (
        Field(None, description="商品发货信息")
    )
    extra_service: Optional[GetOrderOrderOrderDetailProductInfosExtraService] = Field(
        None, description="商品额外服务信息"
    )
    logistics_service: Optional[
        GetOrderOrderOrderDetailProductInfosLogisticsService
    ] = Field(
        None,
        description="商品物流服务信息，每种物流服务对应一个子字段，可同时包含多种服务",
    )
    use_deduction: Optional[bool] = Field(None, description="是否使用了会员积分抵扣")
    deduction_price: Optional[int] = Field(
        None, description="会员积分抵扣金额，单位为分"
    )
    voucher_list: Optional[list[GetOrderOrderOrderDetailProductInfosVoucherList]] = (
        Field(None, description="本地生活券码信息")
    )
    order_product_coupon_info_list: Optional[
        list[GetOrderOrderOrderDetailProductInfosOrderProductCouponInfoList]
    ] = Field(None, description="商品优惠券信息")
    delivery_deadline: Optional[JSONNumber] = Field(
        None, description="商品发货时效，超时此时间未发货即为发货超时"
    )
    merchant_discounted_price: Optional[int] = Field(
        None, description="商家优惠金额，单位为分"
    )
    finder_discounted_price: Optional[int] = Field(
        None, description="达人优惠金额，单位为分"
    )
    is_free_gift: Optional[JSONNumber] = Field(
        None, description="是否赠品，非必填，赠品商品返回，1:是赠品"
    )
    vip_discounted_price: Optional[int] = Field(
        None, description="订单内商品维度会员权益优惠金额"
    )
    product_unique_id: Optional[str] = Field(
        None, description="商品常量编号，订单内商品唯一标识，下单后不会发生变化"
    )
    change_sku_info: Optional[GetOrderOrderOrderDetailProductInfosChangeSkuInfo] = (
        Field(None, description="收礼后发货前更换sku信息")
    )
    free_gift_info: Optional[GetOrderOrderOrderDetailProductInfosFreeGiftInfo] = Field(
        None, description="赠品信息"
    )
    bulk_buy_discounted_price: Optional[int] = Field(
        None,
        alias="bulkbuy_discounted_price",
        description="订单内商品维度一起买优惠金额",
    )
    national_subsidy_discounted_price: Optional[int] = Field(
        None, description="订单内商品维度国补优惠金额"
    )
    dropship_info: Optional[GetOrderOrderOrderDetailProductInfosDropShipInfo] = Field(
        None, description="代发单相关信息"
    )
    is_flash_sale: Optional[bool] = Field(None, description="是否闪购商品")
    national_subsidy_merchant_discounted_price: Optional[int] = Field(
        None, description="订单内商品维度地方补贴优惠金额(商家出资)"
    )
    platform_activity_merchant_discounted_price: Optional[int] = Field(
        None,
        description="订单内商品维度活动商家补贴，即参与平台补贴活动时商家通过活动报名价优惠的部分",
    )
    cash_coupon_discounted_price: Optional[int] = Field(
        None, description="订单内商品维度平台券优惠金额"
    )
    limited_discount_discounted_price: Optional[int] = Field(
        None, description="限时抢购优惠金额"
    )
    normal_friends_like_discounted_price: Optional[int] = Field(
        None, description="商家点赞买优惠金额"
    )
    supply_order_product_info: Optional[
        GetOrderOrderOrderDetailProductInfosSupplyOrderProductInfo
    ] = Field(None, description="供货单相关信息")
    custom_info: Optional[GetOrderOrderOrderDetailProductInfosCustomInfo] = Field(
        None, description="商品定制信息"
    )
    sku_merchant_receive_amount: Optional[JSONNumber] = Field(
        None, description="订单内商品维度商家实收金额（含平台补贴分摊）"
    )
    accept_change_sku_info: Optional[
        GetOrderOrderOrderDetailProductInfosAcceptChangeSkuInfo
    ] = Field(None, description="收礼更换sku相关信息")
    order_product_item_list: Optional[
        GetOrderOrderOrderDetailProductInfosOrderProductItemList
    ] = Field(None, description="订单中同一sku_id下每件商品的具体信息")
    voucher_product_info: Optional[
        GetOrderOrderOrderDetailProductInfosVoucherProductInfo
    ] = Field(None, description="本地生活信息")
    dropship_info_list: Optional[list[dict[str, JSONValue]]] = Field(
        None, description="商品代发信息列表（拆件分配场景，每份对应一条"
    )
    point_discounted_price: Optional[int] = Field(
        None, description="订单内商品维度小店金币抵扣优惠金额"
    )


class GetOrderOrderOrderDetailPayInfo(BaseResponse):
    payment_method: Optional[JSONNumber] = Field(
        None, description="支付方式，已支付订单会返回本字段"
    )
    pay_time: Optional[int] = Field(None, description="支付时间")
    transaction_id: Optional[str] = Field(None, description="支付订单号")
    prepay_id: Optional[str] = Field(None, description="预支付交易会话标识")
    prepay_time: Optional[int] = Field(None, description="预支付时间")


class GetOrderOrderOrderDetailPriceInfo(BaseResponse):
    product_price: Optional[int] = Field(None, description="商品总价，单位为分")
    order_price: Optional[int] = Field(None, description="用户实付金额")
    freight: Optional[int] = Field(None, description="运费，单位为分")
    discounted_price: Optional[int] = Field(
        None, description="商家优惠金额，单位为分，非必填，有商家优惠时返回"
    )
    is_discounted: Optional[bool] = Field(None, description="是否有商家优惠券优惠")
    original_order_price: Optional[int] = Field(
        None,
        description="订单原始价格，单位为分，original_order_price=product_price+freigh",
    )
    estimate_product_price: Optional[int] = Field(
        None, description="商品预估价格，单位为分"
    )
    change_down_price: Optional[int] = Field(
        None, description="改价后降低金额，单位为分"
    )
    change_freight: Optional[int] = Field(None, description="改价后运费，单位为分")
    is_change_freight: Optional[bool] = Field(None, description="是否修改运费")
    use_deduction: Optional[bool] = Field(None, description="是否使用了会员积分抵扣")
    deduction_price: Optional[int] = Field(
        None, description="会员积分抵扣金额，单位为分"
    )
    merchant_receieve_price: Optional[int] = Field(
        None, description="商家实收金额，单位为分"
    )
    merchant_discounted_price: Optional[int] = Field(
        None, description="商家优惠金额，单位为分，含义同discounted_price，必填"
    )
    finder_discounted_price: Optional[int] = Field(
        None, description="达人优惠金额，单位为分"
    )
    vip_discounted_price: Optional[int] = Field(
        None, description="订单维度会员权益优惠金额"
    )
    bulk_buy_discounted_price: Optional[int] = Field(
        None, alias="bulkbuy_discounted_price", description="订单维度一起买优惠金额"
    )
    national_subsidy_discounted_price: Optional[int] = Field(
        None, description="订单维度国补优惠金额"
    )
    cash_coupon_discounted_price: Optional[int] = Field(
        None, description="订单维度平台券优惠金额"
    )
    national_subsidy_merchant_discounted_price: Optional[int] = Field(
        None, description="订单维度地方补贴优惠(商家出资)"
    )
    platform_activity_merchant_discounted_price: Optional[int] = Field(
        None,
        description="活动商家补贴，即参与平台补贴活动时商家通过活动报名价优惠的部分",
    )
    limited_discount_discounted_price: Optional[int] = Field(
        None, description="限时抢购优惠金额"
    )
    normal_friends_like_discounted_price: Optional[int] = Field(
        None, description="商家点赞买优惠金额"
    )
    point_discounted_price: Optional[int] = Field(
        None, description="订单维度小店金币抵扣优惠金额"
    )


class GetOrderOrderOrderDetailDeliveryInfoAddressInfoTelNumberExtInfo(BaseResponse):
    real_tel_number: Optional[str] = Field(None, description="脱敏手机号")
    virtual_tel_number: Optional[str] = Field(None, description="完整的虚拟号码")
    virtual_tel_expire_time: Optional[int] = Field(None, description="虚拟号过期时间")
    has_delay_times: Optional[int] = Field(None, description="已延期次数")


class GetOrderOrderOrderDetailDeliveryInfoAddressInfo(BaseResponse):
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
        GetOrderOrderOrderDetailDeliveryInfoAddressInfoTelNumberExtInfo
    ] = Field(None, description="额外的联系方式信息（虚拟号码相关）")
    use_tel_number: Optional[JSONNumber] = Field(
        None, description="0：不使用虚拟号码，1：使用虚拟号码"
    )
    hash_code: Optional[str] = Field(
        None, description="标识当前店铺下一个唯一的用户收货地址"
    )


class GetOrderOrderOrderDetailDeliveryInfoDeliveryProductInfoProductInfos(BaseResponse):
    product_id: Optional[Union[int, str]] = Field(None, description="商品id")
    sku_id: Optional[Union[int, str]] = Field(None, description="商品规格标识")
    product_cnt: Optional[int] = Field(None, description="商品数量")


class GetOrderOrderOrderDetailDeliveryInfoDeliveryProductInfoExtraLogisticsInfoWarehouseAddress(
    BaseResponse
):
    name: Optional[str] = Field(None, description="中转仓收货人姓名")
    mobile: Optional[str] = Field(None, description="联系方式（中转仓官方客服电话）")
    province: Optional[str] = Field(None, description="中转仓所在省份")
    city: Optional[str] = Field(None, description="中转仓所在城市")
    country: Optional[str] = Field(None, description="中转仓所在区域")
    street: Optional[str] = Field(None, description="中转仓所在街道")
    address: Optional[str] = Field(None, description="中转仓详细地址")


class GetOrderOrderOrderDetailDeliveryInfoDeliveryProductInfoExtraLogisticsInfo(
    BaseResponse
):
    waybill_id: Optional[str] = Field(None, description="B段快递单号")
    delivery_id: Optional[str] = Field(None, description="B段快递公司编码")
    warehouse_address: Optional[
        GetOrderOrderOrderDetailDeliveryInfoDeliveryProductInfoExtraLogisticsInfoWarehouseAddress
    ] = Field(None, description="中转仓信息（B段运单发货地）")


class GetOrderOrderOrderDetailDeliveryInfoDeliveryProductInfo(BaseResponse):
    waybill_id: Optional[str] = Field(None, description="快递单号")
    delivery_id: Optional[str] = Field(None, description="快递公司编码")
    product_infos: Optional[
        list[GetOrderOrderOrderDetailDeliveryInfoDeliveryProductInfoProductInfos]
    ] = Field(None, description="包裹中商品信息")
    delivery_name: Optional[str] = Field(None, description="快递公司名称")
    delivery_time: Optional[int] = Field(None, description="发货时间，秒级时间戳")
    deliver_type: Optional[int] = Field(None, description="配送方式")
    extra_logistics_info: Optional[
        list[GetOrderOrderOrderDetailDeliveryInfoDeliveryProductInfoExtraLogisticsInfo]
    ] = Field(None, description="偏远中转订单的B段运单信息，A段单号为原waybill_id字段")


class GetOrderOrderOrderDetailDeliveryInfoAddressUnderReviewTelNumberExtInfo(
    BaseResponse
):
    real_tel_number: Optional[str] = Field(None, description="脱敏手机号")
    virtual_tel_number: Optional[str] = Field(None, description="完整的虚拟号码")
    get_virtual_tel_cnt: Optional[int] = Field(None, description="主动兑换虚拟号码次数")
    virtual_tel_expire_time: Optional[int] = Field(
        None, description="主动兑换的虚拟号码过期时间"
    )


class GetOrderOrderOrderDetailDeliveryInfoAddressUnderReview(BaseResponse):
    user_name: Optional[str] = Field(None, description="收货人姓名")
    postal_code: Optional[str] = Field(None, description="邮编")
    province_name: Optional[str] = Field(None, description="省份")
    city_name: Optional[str] = Field(None, description="城市")
    county_name: Optional[str] = Field(None, description="区")
    detail_info: Optional[str] = Field(None, description="详细地址")
    tel_number: Optional[str] = Field(None, description="联系方式")
    house_number: Optional[str] = Field(None, description="门牌号码")
    virtual_order_tel_number: Optional[str] = Field(
        None,
        description="虚拟发货订单联系方式(deliver_method=1时返回)，具体结构请参考TelNumberExtInfo结构体",
    )
    tel_number_ext_info: Optional[
        GetOrderOrderOrderDetailDeliveryInfoAddressUnderReviewTelNumberExtInfo
    ] = Field(None, description="额外的联系方式信息（虚拟号码相关）")
    use_tel_number: Optional[JSONNumber] = Field(
        None, description="0：不使用虚拟号码，1：使用虚拟号码"
    )
    hash_code: Optional[str] = Field(
        None, description="标识当前店铺下一个唯一的用户收货地址"
    )


class GetOrderOrderOrderDetailDeliveryInfoRechargeInfo(BaseResponse):
    account_no: Optional[str] = Field(
        None,
        description="虚拟商品充值账号，当account_type=qq或phone_number或mail的时候返回",
    )
    account_type: Optional[str] = Field(
        None,
        description="账号充值类型，可选项: weixin(微信号),qq(qq),phone_number(电话号码),mail(邮箱)",
    )
    wx_open_id: Optional[str] = Field(
        None, alias="wx_openid", description='当account_type="weixin"的时候返回'
    )


class GetOrderOrderOrderDetailDeliveryInfoQualityInspectInfo(BaseResponse):
    inspect_status: Optional[int] = Field(None, description="质检状态")


class GetOrderOrderOrderDetailDeliveryInfoSnInfo(BaseResponse):
    sn_code: Optional[str] = Field(None, description="序列号")


class GetOrderOrderOrderDetailDeliveryInfo(BaseResponse):
    address_info: Optional[GetOrderOrderOrderDetailDeliveryInfoAddressInfo] = Field(
        None, description="地址信息"
    )
    delivery_product_info: Optional[
        list[GetOrderOrderOrderDetailDeliveryInfoDeliveryProductInfo]
    ] = Field(None, description="发货物流信息")
    ship_done_time: Optional[int] = Field(None, description="发货完成时间，秒级时间戳")
    deliver_method: Optional[JSONNumber] = Field(
        None,
        description="订单发货方式，0：普通物流，1/3 虚拟发货，由商品的同名字段决定",
    )
    address_under_review: Optional[
        GetOrderOrderOrderDetailDeliveryInfoAddressUnderReview
    ] = Field(
        None,
        description="用户下单后申请修改收货地址，商家同意后该字段会覆盖订单地址信息",
    )
    address_apply_time: Optional[int] = Field(
        None, description="修改地址申请时间，秒级时间戳"
    )
    recharge_info: Optional[GetOrderOrderOrderDetailDeliveryInfoRechargeInfo] = Field(
        None, description="当deliver_method=3的时候返回，虚拟商品充值账户信息"
    )
    e_waybill_order_code: Optional[str] = Field(
        None, alias="ewaybill_order_code", description="电子面单跨店铺取号的订单密钥"
    )
    quality_inspect_type: Optional[int] = Field(
        None,
        description="订单质检类型 2：生鲜类质检； 1：珠宝玉石类质检； 0：不需要； 不传递本字段表示不需要",
    )
    quality_inspect_info: Optional[
        GetOrderOrderOrderDetailDeliveryInfoQualityInspectInfo
    ] = Field(None, description="质检信息，quality_inspect_type>0时返回")
    dropship_flag: Optional[JSONNumber] = Field(None, description="供货商代发标记")
    predict_delivery_time: Optional[int] = Field(None, description="预计发货时间")
    delivery_time_type: Optional[int] = Field(
        None,
        description="发货时效类型： 1: 正常发货； 2: 发货协商； 3: 发货报备. 4: 用户预约; 100: 用户预约暂不发货.",
    )
    intracity_delivery_flag: Optional[JSONNumber] = Field(
        None, description="同城发货标记"
    )
    express_type: Optional[int] = Field(
        None, description="物流履约方式，枚举值见ExpressType"
    )
    sn_code_flag: Optional[int] = Field(
        None, description="SN码标记 1: 发货时需要传入SN码"
    )
    sn_info: Optional[GetOrderOrderOrderDetailDeliveryInfoSnInfo] = Field(
        None, description="SN码信息"
    )


class GetOrderOrderOrderDetailExtInfo(BaseResponse):
    customer_notes: Optional[str] = Field(None, description="用户备注")
    merchant_notes: Optional[str] = Field(None, description="商家备注")
    confirm_receipt_time: Optional[int] = Field(
        None, description="确认收货时间，包括用户主动确认收货和超时自动确认收货"
    )
    finder_id: Optional[str] = Field(None, description="视频号id")
    live_id: Optional[str] = Field(None, description="直播id")
    order_scene: Optional[JSONNumber] = Field(None, description="下单场景")
    vip_order_session_id: Optional[str] = Field(None, description="会员权益-session_id")
    commission_handling_progress: Optional[JSONNumber] = Field(
        None, description="用于判断分佣单是否已生成【0：未生成 1:已生成】"
    )
    merchant_notes_tag_color: Optional[JSONNumber] = Field(
        None, description="商家备注颜色"
    )


class GetOrderOrderOrderDetailCouponInfo(BaseResponse):
    user_coupon_id: Optional[Union[int, str]] = Field(None, description="用户优惠券id")


class GetOrderOrderOrderDetailCommissionInfos(BaseResponse):
    sku_id: Optional[int] = Field(None, description="商品skuid")
    nickname: Optional[str] = Field(None, description="分账方昵称")
    type: Optional[int] = Field(
        None,
        description="分账方类型，0：达人【对应的可能为 finder_id，或者为 talent_id】，1：带货机构",
    )
    status: Optional[int] = Field(None, description="分账状态， 1：未结算，2：已结算")
    amount: Optional[JSONNumber] = Field(None, description="分账金额")
    finder_id: Optional[str] = Field(None, description="达人视频号id")
    open_finder_id: Optional[str] = Field(
        None, alias="openfinderid", description="达人openfinderid"
    )
    talent_id: Optional[str] = Field(None, description="新带货达人 id")
    agency_id: Optional[str] = Field(None, description="带货机构 id")


class GetOrderOrderOrderDetailSharerInfo(BaseResponse):
    sharer_open_id: Optional[str] = Field(
        None, alias="sharer_openid", description="分享员openid"
    )
    sharer_union_id: Optional[str] = Field(
        None, alias="sharer_unionid", description="分享员unionid"
    )
    sharer_type: Optional[int] = Field(
        None, description="分享员类型，0：普通分享员，1：店铺分享员"
    )
    share_scene: Optional[JSONNumber] = Field(None, description="分享场景")
    handling_progress: Optional[JSONNumber] = Field(
        None, description="分享员数据是否已经解析完成【1:解析完成 0:解析中】"
    )


class GetOrderOrderOrderDetailSettleInfo(BaseResponse):
    predict_commission_fee: Optional[int] = Field(
        None, description="预计技术服务费，单位为分"
    )
    commission_fee: Optional[int] = Field(
        None, description="实际技术服务费，单位为分（未发起结算时本字段为空）"
    )
    predict_wecoin_commission: Optional[int] = Field(
        None, description="预计人气卡返佣金额，单位为分"
    )
    wecoin_commission: Optional[int] = Field(
        None, description="实际人气卡返佣金额，单位为分（未发起结算时本字段为空）"
    )
    settle_time: Optional[int] = Field(None, description="商家结算时间")


class GetOrderOrderOrderDetailSkuSharerInfos(BaseResponse):
    sharer_open_id: Optional[str] = Field(
        None, alias="sharer_openid", description="分享员openid"
    )
    sharer_union_id: Optional[str] = Field(
        None, alias="sharer_unionid", description="分享员unionid"
    )
    sharer_type: Optional[int] = Field(
        None, description="分享员类型，0：普通分享员，1：店铺分享员"
    )
    share_scene: Optional[JSONNumber] = Field(None, description="分享场景")
    sku_id: Optional[str] = Field(None, description="商品skuid")
    from_wecom: Optional[bool] = Field(None, description="是否来自企微分享")


class GetOrderOrderOrderDetailAgentInfo(BaseResponse):
    agent_finder_id: Optional[str] = Field(None, description="授权视频号id")
    agent_finder_nickname: Optional[str] = Field(None, description="授权视频号昵称")


class GetOrderOrderOrderDetailSourceInfos(BaseResponse):
    sku_id: Optional[str] = Field(None, description="商品skuid")
    account_type: Optional[int] = Field(
        None,
        description="带货账户类型，1：视频号，2：公众号，3：小程序，4：企业微信，5：带货达人，6：服务号，1000：带货机构",
    )
    account_id: Optional[str] = Field(
        None,
        description="带货账户id，如果带货账户类型是视频号，此id为视频号id; 如果带货类型为 公众号/小程序， 此id 为对应 公众号/小程序 的appid",
    )
    sale_channel: Optional[JSONNumber] = Field(
        None,
        description="销售渠道， 0：关联账号，1：合作账号，100：联盟达人带货，101：联盟带货机构推广",
    )
    account_nickname: Optional[str] = Field(None, description="带货账户昵称")
    content_type: Optional[int] = Field(
        None, description="带货内容类型，1：企微成员转发"
    )
    content_id: Optional[str] = Field(
        None, description="带货内容id，取决于带货内容类型（企微成员user_id）"
    )
    promoter_head_supplier_id: Optional[str] = Field(
        None, description="自营推客推广的带货机构id"
    )
    original_id: Optional[str] = Field(
        None, description="公众号/服务号 id，仅在account_type=2/6的情况下返回"
    )


class GetOrderOrderOrderDetailRefundInfo(BaseResponse):
    refund_freight: Optional[JSONNumber] = Field(
        None, description="退还运费金额，礼物订单(is_present=true)可能存在"
    )


class GetOrderOrderOrderDetailGuideInfoWeComGuideInfos(BaseResponse):
    sku_id: Optional[str] = Field(None, description="商品skuid")
    corp_id: Optional[str] = Field(None, description="企业ID")
    user_id: Optional[str] = Field(None, description="企微用户ID")
    staff_id: Optional[str] = Field(None, description="工号")
    share_time: Optional[int] = Field(None, description="分享时间，秒级时间戳")
    remark: Optional[str] = Field(None, description="备注信息")
    finder_nickname: Optional[str] = Field(None, description="导购视频号昵称")


class GetOrderOrderOrderDetailGuideInfo(BaseResponse):
    wecom_guide_infos: Optional[
        list[GetOrderOrderOrderDetailGuideInfoWeComGuideInfos]
    ] = Field(None, description="企微导购信息")


class GetOrderOrderOrderDetail(BaseResponse):
    product_infos: Optional[list[GetOrderOrderOrderDetailProductInfos]] = Field(
        None, description="商品列表"
    )
    pay_info: Optional[GetOrderOrderOrderDetailPayInfo] = Field(
        None, description="支付信息"
    )
    price_info: Optional[GetOrderOrderOrderDetailPriceInfo] = Field(
        None, description="价格信息"
    )
    delivery_info: Optional[GetOrderOrderOrderDetailDeliveryInfo] = Field(
        None, description="配送信息"
    )
    ext_info: Optional[GetOrderOrderOrderDetailExtInfo] = Field(
        None, description="额外信息"
    )
    coupon_info: Optional[GetOrderOrderOrderDetailCouponInfo] = Field(
        None, description="优惠券信息"
    )
    commission_infos: Optional[list[GetOrderOrderOrderDetailCommissionInfos]] = Field(
        None, description="分佣信息"
    )
    sharer_info: Optional[GetOrderOrderOrderDetailSharerInfo] = Field(
        None, description="分享员信息【已经下线，不再维护】"
    )
    settle_info: Optional[GetOrderOrderOrderDetailSettleInfo] = Field(
        None, description="结算信息"
    )
    sku_sharer_infos: Optional[list[GetOrderOrderOrderDetailSkuSharerInfos]] = Field(
        None, description="分享员信息【已经下线，不再维护】"
    )
    agent_info: Optional[GetOrderOrderOrderDetailAgentInfo] = Field(
        None, description="授权账号信息"
    )
    source_infos: Optional[list[GetOrderOrderOrderDetailSourceInfos]] = Field(
        None, description="订单来源信息"
    )
    refund_info: Optional[GetOrderOrderOrderDetailRefundInfo] = Field(
        None, description="订单退款信息"
    )
    greeting_card_info: Optional[GetOrderOrderOrderDetailGreetingCardInfo] = Field(
        None, description="需代写的商品贺卡信息"
    )
    custom_info: Optional[GetOrderOrderOrderDetailProductInfosCustomInfo] = Field(
        None, description="商品定制信息"
    )
    guide_info: Optional[GetOrderOrderOrderDetailGuideInfo] = Field(
        None, description="订单导购信息"
    )


class GetOrderOrderAfterSaleDetailAfterSaleOrderList(BaseResponse):
    after_sale_order_id: Optional[Union[int, str]] = Field(
        None, alias="aftersale_order_id", description="售后单ID"
    )
    status: Optional[int] = Field(
        None, description="售后单状态(已废弃，请勿使用，售后信息请调用售后接口）"
    )


class GetOrderOrderAfterSaleDetail(BaseResponse):
    after_sale_order_list: Optional[
        list[GetOrderOrderAfterSaleDetailAfterSaleOrderList]
    ] = Field(None, alias="aftersale_order_list", description="售后单列表")
    on_after_sale_order_cnt: Optional[JSONNumber] = Field(
        None, alias="on_aftersale_order_cnt", description="正在售后流程的售后单数"
    )


class GetOrderOrderOrderPresentInfo(BaseResponse):
    present_note: Optional[str] = Field(None, description="礼物订单留言")
    present_giver_open_id: Optional[str] = Field(
        None,
        alias="present_giver_openid",
        description="礼物订单赠送者openid,仅送礼订单返回该字段",
    )
    present_giver_union_id: Optional[str] = Field(
        None,
        alias="present_giver_unionid",
        description="礼物订单赠送者在开放平台的唯一标识符，若当前微信小店已绑定到微信开放平台账号下，绑定成功后产生的订单会返回，详见UnionID 机制说明",
    )
    present_order_id_str: Optional[int] = Field(None, description="礼物订单ID")
    present_send_type: Optional[int] = Field(None, description="礼物单类型")
    is_b2c_free_present: Optional[bool] = Field(None, description="礼物单是否付款")


class GetOrderOrderIntraCityOrderInfo(BaseResponse):
    shop_id: Optional[str] = Field(None, description="门店id")
    predict_arrive_start_time: Optional[int] = Field(
        None, description="预计送达开始时间"
    )
    predict_arrive_end_time: Optional[int] = Field(None, description="预计送达结束时间")
    predict_arrive_time_type: Optional[int] = Field(None, description="配送类型")


class GetOrderOrderUserInfo(BaseResponse):
    head_img_url: Optional[str] = Field(None, description="头像图片链接")
    nickname: Optional[JSONValue] = Field(None, description="用户昵称")


class GetOrderOrderRiskInfoRiskItems(BaseResponse):
    risk_type: Optional[int] = Field(None, description="风控类型")
    risk_status: Optional[int] = Field(None, description="风控状态")
    risk_desc: Optional[str] = Field(None, description="风控信息描述")


class GetOrderOrderRiskInfo(BaseResponse):
    risk_items: Optional[list[GetOrderOrderRiskInfoRiskItems]] = Field(
        None, description="订单风控信息列表"
    )


class GetOrderOrder(BaseResponse):
    order_id: Optional[Union[int, str]] = Field(None, description="订单ID")
    create_time: Optional[int] = Field(None, description="创建时间，秒级时间戳")
    update_time: Optional[int] = Field(None, description="更新时间，秒级时间戳")
    status: Optional[int] = Field(None, description="订单状态")
    order_detail: Optional[GetOrderOrderOrderDetail] = Field(
        None, description="订单详细数据信息"
    )
    after_sale_detail: Optional[GetOrderOrderAfterSaleDetail] = Field(
        None, alias="aftersale_detail", description="售后信息"
    )
    open_id: Optional[str] = Field(
        None,
        alias="openid",
        description="订单归属人身份标识，在自购场景为支付者（买家），在礼物场景为收礼者",
    )
    union_id: Optional[str] = Field(
        None, alias="unionid", description="订单归属人在开放平台的唯一标识符"
    )
    is_present: Optional[bool] = Field(None, description="是否礼物订单")
    present_order_id: Optional[int] = Field(None, description="礼物id【废弃】")
    present_note: Optional[str] = Field(None, description="礼物订单留言")
    present_giver_open_id: Optional[str] = Field(
        None,
        alias="present_giver_openid",
        description="礼物订单赠送者openid,仅送礼订单返回该字段",
    )
    present_giver_union_id: Optional[str] = Field(
        None,
        alias="present_giver_unionid",
        description="礼物订单赠送者在开放平台的唯一标识符，若当前微信小店已绑定到微信开放平台账号下，绑定成功后产生的订单会返回，详见UnionID 机制说明",
    )
    present_order_id_str: Optional[int] = Field(None, description="礼物订单ID")
    present_send_type: Optional[int] = Field(None, description="礼物单类型")
    order_present_info: Optional[GetOrderOrderOrderPresentInfo] = Field(
        None, description="订单对应礼物单信息"
    )
    is_flash_sale_order: Optional[bool] = Field(None, description="是否闪购订单")
    intra_city_order_info: Optional[GetOrderOrderIntraCityOrderInfo] = Field(
        None, description="同城单信息"
    )
    voucher_order_status: Optional[int] = Field(
        None, description="本地生活订单预约状态"
    )
    user_info: Optional[GetOrderOrderUserInfo] = Field(
        None, description="潮玩订单用户信息"
    )
    risk_info: Optional[GetOrderOrderRiskInfo] = Field(None, description="订单风控信息")


class GetOrderResponse(BaseResponse):
    order: Optional[GetOrderOrder] = Field(None, description="订单结构")


class SearchOrderResponse(BaseResponse):
    order_id_list: Optional[list[JSONValue]] = Field(None, description="订单号列表")
    next_key: Optional[str] = Field(None, description="分页参数，下一个页请求回传")
    has_more: Optional[bool] = Field(None, description="是否还有下一页, true:有下一页")
    orders: Optional[list[str]] = Field(None, description="订单列表")


class GetPresentSubOrderResponse(BaseResponse):
    order_ids: Optional[list[str]] = Field(None, description="订单号列表")


class GetPreShipmentChangeSkuWaitHandleListResponse(BaseResponse):
    order_ids: Optional[list[str]] = Field(
        None, description="等待商家处理的换款请求订单id"
    )


class DecodeSensitiveInfoAddressInfo(BaseResponse):
    user_name: Optional[str] = Field(None, description="收货人姓名")
    postal_code: Optional[str] = Field(None, description="邮编")
    province_name: Optional[str] = Field(None, description="省份")
    city_name: Optional[str] = Field(None, description="城市")
    county_name: Optional[str] = Field(None, description="区")
    detail_info: Optional[str] = Field(None, description="详细地址")
    national_code: Optional[str] = Field(None, description="国家码")
    tel_number: Optional[str] = Field(
        None, description="联系方式，如果使用了虚拟号，该字段为脱敏电话号码"
    )
    house_number: Optional[str] = Field(None, description="门牌号码")
    virtual_order_tel_number: Optional[str] = Field(
        None,
        description="虚拟发货订单联系方式，在发货方式为无需快递(deliver_method=1)时返回",
    )


class DecodeSensitiveInfoVirtualNumberInfo(BaseResponse):
    virtual_number: Optional[str] = Field(None, description="虚拟号，实名认证后可拨打")
    extension: Optional[str] = Field(None, description="分机号，需实名认证后可拨打")
    expiration: Optional[int] = Field(None, description="过期时间戳")


class DecodeSensitiveInfoResponse(BaseResponse):
    address_info: Optional[DecodeSensitiveInfoAddressInfo] = Field(
        None, description="收货信息"
    )
    virtual_number_info: Optional[DecodeSensitiveInfoVirtualNumberInfo] = Field(
        None, description="虚拟号信息"
    )


class GetRealNumberViewAuditResponse(BaseResponse):
    apply_time: Optional[int] = Field(None, description="申请时间")
    audit_state: Optional[JSONNumber] = Field(
        None, description="审核状态 1 审核中 2 审核拒绝 3 审核通过"
    )
    apply_reason: Optional[str] = Field(None, description="申请原因")
    task_id: Optional[int] = Field(None, description="申请id")


class ApplyVirtualNumberAgainResponse(BaseResponse):
    virtual_number: Optional[str] = Field(None, description="虚拟号")
    extension: Optional[str] = Field(None, description="分机号")
    apply_quota: Optional[int] = Field(None, description="剩余申请次数")


class DelayVirtualNumberResponse(BaseResponse):
    expiration: Optional[int] = Field(None, description="过期时间，秒级时间戳")
    available_extend_num: Optional[int] = Field(None, description="可延期次数")


class PrivateNumberAddPhoneResponse(BaseResponse):
    qr_code_url: Optional[str] = Field(
        None,
        alias="qrcode_url",
        description="认证链接，获取认证链接后在手机上打开进入运营商的页面进行实名认证",
    )
    status: Optional[int] = Field(
        None, description="认证状态。1=认证成功，2=认证失败，3=运营商审核中"
    )


class PrivateNumberGetShopPhoneResponse(BaseResponse):
    status: Optional[int] = Field(None, description="认证状态")
    fail_reason: Optional[str] = Field(None, description="审核失败原因")


class QueryDeliveryNegotiationNegotiationList(BaseResponse):
    order_id: Optional[str] = Field(None, description="订单ID")
    original_delivery_time: Optional[int] = Field(None, description="原发货时间(s)")
    predict_delivery_time: Optional[int] = Field(None, description="预计发货时间(s)")
    state: Optional[JSONNumber] = Field(None, description="状态")
    reason: Optional[JSONNumber] = Field(None, description="理由")
    remark: Optional[str] = Field(None, description="备注")
    deadline: Optional[JSONNumber] = Field(None, description="截止处理时间(s)")
    create_time: Optional[int] = Field(None, description="申请时间")
    update_time: Optional[int] = Field(None, description="更新时间")


class QueryDeliveryNegotiationResponse(BaseResponse):
    negotiation_list: Optional[list[QueryDeliveryNegotiationNegotiationList]] = Field(
        None, description="协商结果列表"
    )


class PullShopUserBookingListRecordList(BaseResponse):
    order_id: Optional[Union[int, str]] = Field(None, description="订单ID")
    booking_type: Optional[int] = Field(
        None, description="预约类型 1=指定时间发货 2=暂不发货"
    )
    booking_predict_time: Optional[int] = Field(None, description="用户预约的发货时间")
    original_delivery_time: Optional[int] = Field(None, description="原承诺发货时间")
    order_create_time: Optional[int] = Field(None, description="订单创建时间")
    create_time: Optional[int] = Field(None, description="用户预约时间")
    update_time: Optional[int] = Field(None, description="记录更新时间")


class PullShopUserBookingListResponse(BaseResponse):
    record_list: Optional[list[PullShopUserBookingListRecordList]] = Field(
        None, description="记录列表"
    )
    next_page: Optional[PullShopUserBookingListNextPage] = Field(
        None, description="下一页标识"
    )
    total: Optional[int] = Field(None, ge=0, description="记录总数")


class SetBlindBoxItemFailItemList(BaseResponse):
    product_id: Optional[str] = Field(None, description="商品id")
    sku_id: Optional[str] = Field(None, description="商品skuid")
    item_unique_id: Optional[str] = Field(None, description="某件商品的常量编号")
    err_code: Optional[Union[int, str]] = Field(
        None, alias="errcode", description="错误码"
    )
    err_msg: Optional[str] = Field(None, alias="errmsg", description="错误信息")


class SetBlindBoxItemResponse(BaseResponse):
    fail_item_list: Optional[SetBlindBoxItemFailItemList] = Field(
        None, description="设置失败的盲盒款式列表"
    )


def _numeric_order_id(value: object) -> object:
    if isinstance(value, str) and value.isascii() and value.isdecimal():
        return int(value)
    return value


# The list returns decimal strings; these update endpoints specify a JSON number.
NumericOrderId = Annotated[int, BeforeValidator(_numeric_order_id)]


class OrderTimeRange(RequestFields, total=False):
    start_time: Required[int]
    end_time: Required[int]


class GetOrderListRequest(BaseRequest):
    create_time_range: Optional[RequestObject[OrderTimeRange]] = Field(
        None, description="订单创建时间范围，时间范围至少填一个。"
    )
    update_time_range: Optional[RequestObject[OrderTimeRange]] = Field(
        None, description="订单更新时间范围，时间范围至少填一个。"
    )
    status: Optional[int] = Field(None, description="订单状态，具体枚举值请参考下文。")
    open_id: Optional[str] = Field(
        None,
        alias="openid",
        description="买家身份标识，可通过 订单下单通知、订单通知：合作帐号小程序 获取。",
    )
    page_size: Optional[int] = Field(None, le=100, description="每页数量(不超过100)。")
    next_key: Optional[str] = Field(None, description="分页参数，上一页请求返回。")

    @model_validator(mode="after")
    def validate_time_ranges(self):
        if self.create_time_range is None and self.update_time_range is None:
            raise ValueError("Provide create_time_range or update_time_range")
        for period in (self.create_time_range, self.update_time_range):
            if period is not None:
                check_timestamp_span(
                    period["start_time"], period["end_time"], 7 * 86400
                )
        return self


class GetOrderRequest(BaseRequest):
    order_id: str = Field(description="订单 ID，可通过 获取订单列表 接口获取。")


class SearchOrderRequest(BaseRequest):
    search_condition: RequestObject[SearchConditionFields] = Field(
        min_length=1,
        description="搜索条件，备注：搜索条件下的参数必须至少设置一个字段，否则接口报错。",
    )
    on_after_sale_order_exist: Optional[int] = Field(
        None,
        alias="on_aftersale_order_exist",
        description="售后筛选：省略查全部订单，0 查无进行中售后的订单，1 查至少有一笔进行中售后的订单。",
    )
    status: Optional[int] = Field(None, description="订单状态。")
    page_size: int = Field(le=100, description="每页数量(不超过100)。")
    next_key: Optional[str] = Field(None, description="分页参数，上一页请求返回。")


class ChangeOrderPriceRequest(BaseRequest):
    order_id: NumericOrderId = Field(description="订单id，可通过获取订单列表接口获取。")
    change_order_infos: List[RequestObject[ChangeOrderInfosFields]] = Field(
        description="商品信息。"
    )
    change_express: bool = Field(description="是否修改运费。")
    express_fee: Optional[int] = Field(
        None,
        description="修改后的运费价格（change_express=true时要指定，不填默认为0），以分为单位。",
    )

    @model_validator(mode="after")
    def default_express_fee(self):
        if self.express_fee is None and self.change_express:
            self.express_fee = 0
        return self


class ChangeMerchantNotesRequest(BaseRequest):
    order_id: str = Field(description="订单id，可通过获取订单列表接口获取。")
    merchant_notes: str = Field(description="备注内容。")
    merchant_notes_tag_color: Optional[int] = Field(
        None, description="商家备注标签颜色。"
    )


class ChangeOrderAddressRequest(BaseRequest):
    order_id: NumericOrderId = Field(description="订单id，可通过获取订单列表接口获取。")
    user_address: RequestObject[UserAddressFields] = Field(description="新地址。")


class ChangeDeliveryInfoRequest(BaseRequest):
    order_id: NumericOrderId = Field(description="订单id，可通过获取订单列表接口获取。")
    delivery_list: Optional[List[RequestObject[DeliveryListFields]]] = Field(
        None, description="整单物流信息，不支持拆单。"
    )
    change_infos: Optional[List[RequestObject[ChangeInfosFields]]] = Field(
        None, description="更新包裹物流信息，支持拆单。"
    )


class AcceptOrderAddressModifyApplyRequest(BaseRequest):
    order_id: str = Field(description="订单id，可通过获取订单列表接口获取。")


class RejectOrderAddressModifyApplyRequest(BaseRequest):
    order_id: str = Field(description="订单 ID，可通过 获取订单列表 接口获取。")


class SubmitFreshInspectInfoRequest(BaseRequest):
    order_id: str = Field(description="订单id。")
    audit_items: List[RequestObject[AuditItemsFields]] = Field(description="审核项。")


class PresentNoteRequest(BaseRequest):
    present_order_id: str = Field(description="礼物订单ID。")
    notes: str = Field(description="礼物订单备注信息。")


class GetPresentSubOrderRequest(BaseRequest):
    present_order_id: str = Field(description="礼物单号。")


class GetPreShipmentChangeSkuWaitHandleListRequest(BaseRequest):
    page: int = Field(description="分页参数。")
    page_size: int = Field(description="每一页需要展示的条数。")


class ApprovePreShipmentChangeSkuRequest(BaseRequest):
    order_id: str = Field(description="订单id。")


class RejectPreShipmentChangeSkuRequest(BaseRequest):
    order_id: str = Field(description="订单id。")


class DecodeSensitiveInfoRequest(BaseRequest):
    order_id: str = Field(description="订单 id。")


class ApplyRealNumberRequest(BaseRequest):
    order_id: str = Field(description="订单号。")
    apply_type: int = Field(description="申请原因枚举值。")
    apply_reason: str = Field(description="申请原因。")
    pic_media_ids: List[JSONValue] = Field(
        min_length=1, max_length=5, description="申请原因图片证明， 1-5 张。"
    )


class GetRealNumberViewAuditRequest(BaseRequest):
    order_id: str = Field(description="订单号。")


class ApplyVirtualNumberAgainRequest(BaseRequest):
    order_id: str = Field(description="订单号。")


class DelayVirtualNumberRequest(BaseRequest):
    order_id: str = Field(
        min_length=19, max_length=19, description="订单号，19位数字字符串。"
    )
    has_delay_times: Optional[int] = Field(
        0, description="当前已延期次数，可通过获取订单详情接口拿到，不填默认为 0。"
    )


class PrivateNumberAddPhoneRequest(BaseRequest):
    mobile: str = Field(description="待认证的手机号。")
    verify_code: str = Field(description="通过获取短信验证码接口获取的短信验证码。")
    wx_username: str = Field(alias="wxusername", description="小店成员的微信号。")


class PrivateNumberSendVerifyCodeRequest(BaseRequest):
    mobile: str = Field(description="需要实名认证的手机号。")


class PrivateNumberGetShopPhoneRequest(BaseRequest):
    mobile: str = Field(description="用于查询的手机号。")


class SubmitDeliveryNegotiationRequest(BaseRequest):
    order_id: str = Field(description="订单ID。")
    predict_delivery_time: int = Field(description="预计发货时间(秒级时间戳)。")
    reason: int = Field(description="协商原因。")
    remark: Optional[str] = Field(None, description="备注。")


class QueryDeliveryNegotiationRequest(BaseRequest):
    order_id_list: List[int] = Field(description="订单ID数组。")


class PullShopUserBookingListRequest(BaseRequest):
    order_id_list: Optional[List[int]] = Field(None, description="订单ID数组。")
    booking_type: Optional[int] = Field(None, description="用户预约类型。")
    time_range_order_create: RequestObject[TimeRangeOrderCreateFields] = Field(
        description="下单时间范围（间隔不超过7天）。"
    )
    time_range_booking_predict: RequestObject[TimeRangeBookingPredictFields] = Field(
        description="预约发货时间范围（间隔不超过7天）。"
    )
    page_info: Optional[RequestObject[BookingPageInfo]] = Field(
        None, description="页码信息。"
    )

    @model_validator(mode="after")
    def check_time_ranges(self):
        for period in (self.time_range_order_create, self.time_range_booking_predict):
            start, end = period.get("start_time"), period.get("end_time")
            if start is not None and end is not None:
                check_timestamp_span(start, end, 7 * 24 * 3600)
        return self


class SetBlindBoxItemRequest(BaseRequest):
    order_id: str = Field(description="订单号。")
    item_list: Union[
        RequestObject[ItemListFields], List[RequestObject[ItemListFields]]
    ] = Field(description="回传的盲盒款式列表。")
