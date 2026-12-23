"""微信小店订单的数据模型."""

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
    """搜索条件的字段.

    Attributes:
        title: 标题。
        sku_code: SKU 编码。
        user_name: 用户名称。
        tel_number: 电话号码。
        order_id: 订单 ID。
        merchant_notes: 商户备注。
        customer_notes: 客户备注。
        tel_number_last4: 电话号码后四位。
        address_under_review: 是否筛选收货地址审核中的订单。
        present_order_id: 赠礼订单 ID。
    """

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
    """商品信息条目.

    Attributes:
        product_id: 商品 ID。
        sku_id: SKU 标识。
        change_price: 修改后的商品实付价格。
    """

    product_id: Optional[JSONNumber]
    sku_id: Optional[JSONNumber]
    change_price: Optional[JSONNumber]


class UserAddressFields(RequestFields, total=False):
    """新地址的字段.

    Attributes:
        user_name: 用户名称。
        postal_code: 邮政编码。
        province_name: 省份名称。
        city_name: 城市名称。
        county_name: 区县名称。
        detail_info: 详情信息。
        national_code: 国家或地区代码。
        tel_number: 电话号码。
        house_number: 门牌号。
        virtual_order_tel_number: 虚拟订单联系电话。
    """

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
    """商品明细.

    Attributes:
        product_id: 商品 ID。
        sku_id: SKU 标识。
        product_cnt: 商品数量。
    """

    product_id: Optional[str]
    sku_id: Optional[str]
    product_cnt: Optional[JSONNumber]


class DeliveryListFields(RequestFields, total=False):
    """整单物流信息条目.

    Attributes:
        deliver_type: 发货方式，1:自寄快递发货，目前仅支持 1。
        delivery_id: 配送服务商 ID。
        waybill_id: 运单号。
        product_infos: 商品详情列表。
    """

    deliver_type: Optional[JSONNumber]
    delivery_id: Optional[str]
    waybill_id: Optional[str]
    product_infos: Optional[list[ProductInfosFields]]


class OldFields(RequestFields, total=False):
    """更新前的物流信息.

    Attributes:
        delivery_id: 配送服务商 ID。
        waybill_id: 运单号。
        product_infos: 商品详情列表。
    """

    delivery_id: Optional[str]
    waybill_id: Optional[str]
    product_infos: Optional[list[ProductInfosFields]]


class NewFields(RequestFields, total=False):
    """更新后的物流信息.

    Attributes:
        delivery_id: 配送服务商 ID。
        waybill_id: 运单号。
        product_infos: 商品详情列表。
    """

    delivery_id: Optional[str]
    waybill_id: Optional[str]
    product_infos: Optional[list[ProductInfosFields]]


class ChangeInfosFields(RequestFields, total=False):
    """更新包裹物流信息条目.

    Attributes:
        old: 原值。
        new: 新值。
    """

    old: Optional[OldFields]
    new: Optional[NewFields]


class AuditItemsFields(RequestFields, total=False):
    """审核项条目.

    Attributes:
        item_name: 条目名称。
        item_value: 条目值。
    """

    item_name: Optional[str]
    item_value: Optional[str]


class TimeRangeOrderCreateFields(RequestFields, total=False):
    """下单时间范围的字段.

    Attributes:
        start_time: 开始时间。
        end_time: 结束时间。
    """

    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]


class TimeRangeBookingPredictFields(RequestFields, total=False):
    """预约发货时间范围的字段.

    Attributes:
        start_time: 开始时间。
        end_time: 结束时间。
    """

    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]


class ItemListFields(RequestFields, total=False):
    """回传的盲盒款式条目.

    Attributes:
        product_id: 商品 ID。
        sku_id: SKU 标识。
        item_unique_id: 条目唯一标识。
        blind_box_item_id: 盲盒商品 ID。
    """

    product_id: Optional[str]
    sku_id: Optional[str]
    item_unique_id: Optional[str]
    blind_box_item_id: Optional[str]


class BookingPageInfo(RequestFields, total=False):
    """页码信息.

    Attributes:
        limit: 每页返回数量上限，最大值为 100。
    """

    limit: Annotated[Optional[int], Field(default=20, le=100)]


class GetOrderListResponse(BaseResponse):
    """获取订单列表的响应数据.

    Attributes:
        order_id_list: 订单号列表。
        next_key: 分页参数，下一页请求返回。
        has_more: bool 是否还有下一页，true:有下一页。
    """

    order_id_list: Optional[list[str]] = Field(None, description="订单号列表")
    next_key: Optional[str] = Field(None, description="分页参数，下一页请求返回")
    has_more: Optional[bool] = Field(
        None, description="bool 是否还有下一页，true:有下一页"
    )


class GetOrderOrderOrderDetailProductInfosExtraService(BaseResponse):
    """商品额外服务信息.

    Attributes:
        seven_day_return: 7天无理由：0：不支持，1：支持。
        freight_insurance: 商家运费险：0：不支持，1：支持。
    """

    seven_day_return: Optional[JSONNumber] = Field(
        None, description="7天无理由：0：不支持，1：支持"
    )
    freight_insurance: Optional[JSONNumber] = Field(
        None, description="商家运费险：0：不支持，1：支持"
    )


class GetOrderOrderOrderDetailProductInfosLogisticsServiceFaceActivationImages(
    BaseResponse
):
    """核验图片条目.

    Attributes:
        image_url: 核验图片URL。
        image_type: 图片类型：0-未知，1-家电产品照片，2-家电产品外包装照片，3-家电产品与外包装同框照片，4-3C商品SN/IMEI码照片，5-激活界面照片。
        image_create_time: 图片创建时间，秒级时间戳。
    """

    image_url: Optional[str] = Field(None, description="核验图片URL")
    image_type: Optional[int] = Field(
        None,
        description="图片类型：0-未知，1-家电产品照片，2-家电产品外包装照片，3-家电产品与外包装同框照片，4-3C商品SN/IMEI码照片，5-激活界面照片",
    )
    image_create_time: Optional[int] = Field(
        None, description="图片创建时间，秒级时间戳"
    )


class GetOrderOrderOrderDetailProductInfosLogisticsServiceFaceActivation(BaseResponse):
    """商品物流服务的当面激活信息.

    Attributes:
        is_open: 是否开启当面激活服务：0-未开启，1-已开启。
        collect_standard_id: 信息采集标准ID，is_open=1时有效，0表示未配置。
        sn_code: 发货SN码。
        imei1: 发货IMEI1码。
        imei2: 发货IMEI2码。
        activation_status: 激活状态，is_open=1时返回：0-未知（查询异常或无法确定），1-待激活（尚未查询到核验照片），2-已激活（已查询到核验照片）。
        check_status: 核验结果：0-核验未通过，1-核验通过。
        images: 核验图片列表，有可用核验图片时返回。
    """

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
    """商品物流服务信息.

    Attributes:
        face_activation: 当面激活服务信息。
    """

    face_activation: Optional[
        GetOrderOrderOrderDetailProductInfosLogisticsServiceFaceActivation
    ] = Field(None, description="当面激活服务信息")


class GetOrderOrderOrderDetailProductInfosVoucherList(BaseResponse):
    """本地生活券码信息条目.

    Attributes:
        voucher_code: 团购优惠券码。
        time_index: 次序号标识。
        voucher_type: 券类型。
        voucher_buy_amount: 券的售卖价格（分），如果有平台补贴，即为用户实际支付金额加上平台补贴金额。
    """

    voucher_code: Optional[str] = Field(None, description="团购优惠券码")
    time_index: Optional[int] = Field(None, description="次序号标识")
    voucher_type: Optional[int] = Field(None, description="券类型")
    voucher_buy_amount: Optional[JSONNumber] = Field(
        None,
        description="券的售卖价格（分），如果有平台补贴，即为用户实际支付金额加上平台补贴金额",
    )


class GetOrderOrderOrderDetailProductInfosOrderProductCouponInfoList(BaseResponse):
    """商品优惠券信息条目.

    Attributes:
        user_coupon_id: 用户优惠券id。
        coupon_type: 优惠券类型。
        discounted_price: 优惠金额，单位为分，该张优惠券、抵扣该商品的金额。
        coupon_id: 优惠券id。
    """

    user_coupon_id: Optional[str] = Field(None, description="用户优惠券id")
    coupon_type: Optional[int] = Field(None, description="优惠券类型")
    discounted_price: Optional[int] = Field(
        None, description="优惠金额，单位为分，该张优惠券、抵扣该商品的金额"
    )
    coupon_id: Optional[str] = Field(None, description="优惠券id")


class GetOrderOrderOrderDetailProductInfosChangeSkuInfo(BaseResponse):
    """收礼后发货前更换sku信息.

    Attributes:
        preshipment_change_sku_state: 发货前更换sku状态。3：等待商家处理，4：商家审核通过，5：商家拒绝，6：用户主动取消，7：超时默认拒绝。
        old_sku_id: 原sku_id。
        new_sku_id: 用户申请更换的sku_id。
        ddl_time_stamp: 商家处理请求的最后时间，只有当前换款请求处于"等待商家处理"才有值。
    """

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
    """赠品对应的主品信息条目.

    Attributes:
        gift_cnt: 赠品数量。
        task_id: 活动id。
        product_id: 商品id。
        sku_id: 主品sku_id。
    """

    gift_cnt: Optional[int] = Field(None, description="赠品数量")
    task_id: Optional[int] = Field(None, description="活动id")
    product_id: Optional[int] = Field(None, description="商品id")
    sku_id: Optional[int] = Field(None, description="主品sku_id")


class GetOrderOrderOrderDetailProductInfosFreeGiftInfo(BaseResponse):
    """赠品信息.

    Attributes:
        main_product_list: 赠品对应的主品信息。
    """

    main_product_list: Optional[
        list[GetOrderOrderOrderDetailProductInfosFreeGiftInfoMainProductList]
    ] = Field(None, description="赠品对应的主品信息")


class GetOrderOrderOrderDetailProductInfosDropShipInfo(BaseResponse):
    """代发单相关信息.

    Attributes:
        ds_order_id: 代发单号。
    """

    ds_order_id: Optional[int] = Field(None, description="代发单号")


class GetOrderOrderOrderDetailProductInfosSupplyOrderProductInfo(BaseResponse):
    """供货单相关信息.

    Attributes:
        supply_order_id: 供货单号。
    """

    supply_order_id: Optional[int] = Field(None, description="供货单号")


class GetOrderOrderOrderDetailProductInfosAcceptChangeSkuInfo(BaseResponse):
    """收礼更换sku相关信息.

    Attributes:
        change_sku: 收礼是否更换sku，1表示收礼进行了更换。
        old_sku_id: change_sku=1展示，表示旧sku_id。
        receiver_choose_sku: 收礼者是否拉起过选一款半屏，1表示拉起过。
    """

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
    """潮玩拆盒信息.

    Attributes:
        blind_box_series_id: 盲盒系列id。
        out_series_id: 盲盒系列外部id。
        blind_box_item_id: 盲盒款式id。
        title: 盲盒款式标题。
        img_url: 盲盒款式图片链接。
        unwrap_time: 拆盒时间。
    """

    blind_box_series_id: Optional[str] = Field(None, description="盲盒系列id")
    out_series_id: Optional[str] = Field(None, description="盲盒系列外部id")
    blind_box_item_id: Optional[str] = Field(None, description="盲盒款式id")
    title: Optional[str] = Field(None, description="盲盒款式标题")
    img_url: Optional[str] = Field(None, description="盲盒款式图片链接")
    unwrap_time: Optional[int] = Field(None, description="拆盒时间")


class GetOrderOrderOrderDetailProductInfosOrderProductItemList(BaseResponse):
    """订单中同一sku_id下每件商品的具体信息.

    Attributes:
        item_unique_id: 订单中某件商品的常量编号，订单内每一件商品的唯一标识，下单后不会发生变化。
        blind_box_info: 潮玩拆盒信息。
    """

    item_unique_id: Optional[str] = Field(
        None,
        description="订单中某件商品的常量编号，订单内每一件商品的唯一标识，下单后不会发生变化",
    )
    blind_box_info: Optional[
        GetOrderOrderOrderDetailProductInfosOrderProductItemListBlindBoxInfo
    ] = Field(None, description="潮玩拆盒信息")


class GetOrderOrderOrderDetailProductInfosVoucherProductInfo(BaseResponse):
    """本地生活信息.

    Attributes:
        need_appointment: 是否需要预约。
    """

    need_appointment: Optional[JSONNumber] = Field(None, description="是否需要预约")


class GetOrderOrderOrderDetailProductInfos(BaseResponse):
    """商品条目.

    Attributes:
        product_id: 商品id。
        sku_id: 商品skuid。
        thumb_img: sku小图。
        sale_price: 售卖单价，单位为分。
        sku_cnt: sku数量。
        title: 商品标题。
        on_after_sale_sku_cnt: 正在售后/退款流程中的 sku 数量。协议字段为 on_aftersale_sku_cnt。
        finish_after_sale_sku_cnt: 完成售后/退款的 sku 数量。协议字段为 finish_aftersale_sku_cnt。
        sku_code: sku编码（商家自定义编码）。
        market_price: 市场单价，单位为分。
        sku_attrs: sku属性。
        real_price: sku实付总价，取estimate_price和change_price中较小值。
        out_product_id: 商品外部spuid。
        out_sku_id: 商品外部skuid。
        is_discounted: 是否有商家优惠金额，非必填，默认为false。
        estimate_price: 使用所有优惠后sku总价，非必填，有优惠金额时必填。
        is_change_price: 是否修改过价格，非必填，默认为false。
        change_price: 改价后sku总价，非必填，is_change_price为true时有值。
        out_warehouse_id: 区域库存id。
        sku_deliver_info: 商品发货信息。
        extra_service: 商品额外服务信息。
        logistics_service: 商品物流服务信息，每种物流服务对应一个子字段，可同时包含多种服务。
        use_deduction: 是否使用了会员积分抵扣。
        deduction_price: 会员积分抵扣金额，单位为分。
        voucher_list: 本地生活券码信息。
        order_product_coupon_info_list: 商品优惠券信息。
        delivery_deadline: 商品发货时效，超时此时间未发货即为发货超时。
        merchant_discounted_price: 商家优惠金额，单位为分。
        finder_discounted_price: 达人优惠金额，单位为分。
        is_free_gift: 是否赠品，非必填，赠品商品返回，1:是赠品。
        vip_discounted_price: 订单内商品维度会员权益优惠金额。
        product_unique_id: 商品常量编号，订单内商品唯一标识，下单后不会发生变化。
        change_sku_info: 收礼后发货前更换sku信息。
        free_gift_info: 赠品信息。
        bulk_buy_discounted_price: 订单内商品维度一起买优惠金额。协议字段为 bulkbuy_discounted_price。
        national_subsidy_discounted_price: 订单内商品维度国补优惠金额。
        dropship_info: 代发单相关信息。
        is_flash_sale: 是否闪购商品。
        national_subsidy_merchant_discounted_price: 订单内商品维度地方补贴优惠金额(商家出资)。
        platform_activity_merchant_discounted_price: 订单内商品维度活动商家补贴，即参与平台补贴活动时商家通过活动报名价优惠的部分。
        cash_coupon_discounted_price: 订单内商品维度平台券优惠金额。
        limited_discount_discounted_price: 限时抢购优惠金额。
        normal_friends_like_discounted_price: 商家点赞买优惠金额。
        supply_order_product_info: 供货单相关信息。
        custom_info: 商品定制信息。
        sku_merchant_receive_amount: 订单内商品维度商家实收金额（含平台补贴分摊）。
        accept_change_sku_info: 收礼更换sku相关信息。
        order_product_item_list: 订单中同一sku_id下每件商品的具体信息。
        voucher_product_info: 本地生活信息。
        dropship_info_list: 商品代发信息列表（拆件分配场景，每份对应一条）。
        point_discounted_price: 订单内商品维度小店金币抵扣优惠金额。
    """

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
    """支付信息.

    Attributes:
        payment_method: 支付方式，已支付订单会返回本字段。
        pay_time: 支付时间。
        transaction_id: 支付订单号。
        prepay_id: 预支付交易会话标识。
        prepay_time: 预支付时间。
    """

    payment_method: Optional[JSONNumber] = Field(
        None, description="支付方式，已支付订单会返回本字段"
    )
    pay_time: Optional[int] = Field(None, description="支付时间")
    transaction_id: Optional[str] = Field(None, description="支付订单号")
    prepay_id: Optional[str] = Field(None, description="预支付交易会话标识")
    prepay_time: Optional[int] = Field(None, description="预支付时间")


class GetOrderOrderOrderDetailPriceInfo(BaseResponse):
    """价格信息.

    Attributes:
        product_price: 商品总价，单位为分。
        order_price: 用户实付金额。
        freight: 运费，单位为分。
        discounted_price: 商家优惠金额，单位为分，非必填，有商家优惠时返回。
        is_discounted: 是否有商家优惠券优惠。
        original_order_price: 订单原始价格，单位为分，original_order_price=product_price+freigh。
        estimate_product_price: 商品预估价格，单位为分。
        change_down_price: 改价后降低金额，单位为分。
        change_freight: 改价后运费，单位为分。
        is_change_freight: 是否修改运费。
        use_deduction: 是否使用了会员积分抵扣。
        deduction_price: 会员积分抵扣金额，单位为分。
        merchant_receieve_price: 商家实收金额，单位为分。
        merchant_discounted_price: 商家优惠金额，单位为分，含义同discounted_price，必填。
        finder_discounted_price: 达人优惠金额，单位为分。
        vip_discounted_price: 订单维度会员权益优惠金额。
        bulk_buy_discounted_price: 订单维度一起买优惠金额。协议字段为 bulkbuy_discounted_price。
        national_subsidy_discounted_price: 订单维度国补优惠金额。
        cash_coupon_discounted_price: 订单维度平台券优惠金额。
        national_subsidy_merchant_discounted_price: 订单维度地方补贴优惠(商家出资)。
        platform_activity_merchant_discounted_price: 活动商家补贴，即参与平台补贴活动时商家通过活动报名价优惠的部分。
        limited_discount_discounted_price: 限时抢购优惠金额。
        normal_friends_like_discounted_price: 商家点赞买优惠金额。
        point_discounted_price: 订单维度小店金币抵扣优惠金额。
    """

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
    """额外的联系方式信息.

    Attributes:
        real_tel_number: 脱敏手机号。
        virtual_tel_number: 完整的虚拟号码。
        virtual_tel_expire_time: 虚拟号过期时间。
        has_delay_times: 已延期次数。
    """

    real_tel_number: Optional[str] = Field(None, description="脱敏手机号")
    virtual_tel_number: Optional[str] = Field(None, description="完整的虚拟号码")
    virtual_tel_expire_time: Optional[int] = Field(None, description="虚拟号过期时间")
    has_delay_times: Optional[int] = Field(None, description="已延期次数")


class GetOrderOrderOrderDetailDeliveryInfoAddressInfo(BaseResponse):
    """地址信息.

    Attributes:
        user_name: 收货人姓名。
        postal_code: 邮编。
        province_name: 省份。
        city_name: 城市。
        county_name: 区。
        detail_info: 详细地址。
        national_code: 国家码，已废弃，请勿使用。
        tel_number: 联系方式。
        house_number: 门牌号码。
        virtual_order_tel_number: 虚拟发货订单联系方式(deliver_method=1时返回)。
        tel_number_ext_info: 额外的联系方式信息（虚拟号码相关）。
        use_tel_number: 0：不使用虚拟号码，1：使用虚拟号码。
        hash_code: 标识当前店铺下一个唯一的用户收货地址。
    """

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
    """包裹中商品信息条目.

    Attributes:
        product_id: 商品id。
        sku_id: 商品规格标识。
        product_cnt: 商品数量。
    """

    product_id: Optional[Union[int, str]] = Field(None, description="商品id")
    sku_id: Optional[Union[int, str]] = Field(None, description="商品规格标识")
    product_cnt: Optional[int] = Field(None, description="商品数量")


class GetOrderOrderOrderDetailDeliveryInfoDeliveryProductInfoExtraLogisticsInfoWarehouseAddress(
    BaseResponse
):
    """中转仓信息.

    Attributes:
        name: 中转仓收货人姓名。
        mobile: 联系方式（中转仓官方客服电话）。
        province: 中转仓所在省份。
        city: 中转仓所在城市。
        country: 中转仓所在区域。
        street: 中转仓所在街道。
        address: 中转仓详细地址。
    """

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
    """偏远中转订单的B段运单信息条目.

    Attributes:
        waybill_id: B段快递单号。
        delivery_id: B段快递公司编码。
        warehouse_address: 中转仓信息（B段运单发货地）。
    """

    waybill_id: Optional[str] = Field(None, description="B段快递单号")
    delivery_id: Optional[str] = Field(None, description="B段快递公司编码")
    warehouse_address: Optional[
        GetOrderOrderOrderDetailDeliveryInfoDeliveryProductInfoExtraLogisticsInfoWarehouseAddress
    ] = Field(None, description="中转仓信息（B段运单发货地）")


class GetOrderOrderOrderDetailDeliveryInfoDeliveryProductInfo(BaseResponse):
    """发货物流信息条目.

    Attributes:
        waybill_id: 快递单号。
        delivery_id: 快递公司编码。
        product_infos: 包裹中商品信息。
        delivery_name: 快递公司名称。
        delivery_time: 发货时间，秒级时间戳。
        deliver_type: 配送方式。
        extra_logistics_info: 偏远中转订单的B段运单信息，A段单号为原waybill_id字段。
    """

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
    """额外的联系方式信息.

    Attributes:
        real_tel_number: 脱敏手机号。
        virtual_tel_number: 完整的虚拟号码。
        get_virtual_tel_cnt: 主动兑换虚拟号码次数。
        virtual_tel_expire_time: 主动兑换的虚拟号码过期时间。
    """

    real_tel_number: Optional[str] = Field(None, description="脱敏手机号")
    virtual_tel_number: Optional[str] = Field(None, description="完整的虚拟号码")
    get_virtual_tel_cnt: Optional[int] = Field(None, description="主动兑换虚拟号码次数")
    virtual_tel_expire_time: Optional[int] = Field(
        None, description="主动兑换的虚拟号码过期时间"
    )


class GetOrderOrderOrderDetailDeliveryInfoAddressUnderReview(BaseResponse):
    """用户下单后申请修改收货地址的字段.

    Attributes:
        user_name: 收货人姓名。
        postal_code: 邮编。
        province_name: 省份。
        city_name: 城市。
        county_name: 区。
        detail_info: 详细地址。
        tel_number: 联系方式。
        house_number: 门牌号码。
        virtual_order_tel_number: 虚拟发货订单联系方式(deliver_method=1时返回)，具体结构请参考TelNumberExtInfo结构体。
        tel_number_ext_info: 额外的联系方式信息（虚拟号码相关）。
        use_tel_number: 0：不使用虚拟号码，1：使用虚拟号码。
        hash_code: 标识当前店铺下一个唯一的用户收货地址。
    """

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
    """订单发货时的充值信息.

    Attributes:
        account_no: 虚拟商品充值账号，当account_type=qq或phone_number或mail的时候返回。
        account_type: 账号充值类型，可选项: weixin(微信号),qq(qq),phone_number(电话号码),mail(邮箱)。
        wx_open_id: 当account_type="weixin"的时候返回。协议字段为 wx_openid。
    """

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
    """质检信息.

    Attributes:
        inspect_status: 质检状态。
    """

    inspect_status: Optional[int] = Field(None, description="质检状态")


class GetOrderOrderOrderDetailDeliveryInfoSnInfo(BaseResponse):
    """SN码信息.

    Attributes:
        sn_code: 序列号。
    """

    sn_code: Optional[str] = Field(None, description="序列号")


class GetOrderOrderOrderDetailDeliveryInfo(BaseResponse):
    """配送信息.

    Attributes:
        address_info: 地址信息。
        delivery_product_info: 发货物流信息。
        ship_done_time: 发货完成时间，秒级时间戳。
        deliver_method: 订单发货方式，0：普通物流，1/3 虚拟发货，由商品的同名字段决定。
        address_under_review: 用户下单后申请修改收货地址，商家同意后该字段会覆盖订单地址信息。
        address_apply_time: 修改地址申请时间，秒级时间戳。
        recharge_info: 当deliver_method=3的时候返回，虚拟商品充值账户信息。
        e_waybill_order_code: 电子面单跨店铺取号的订单密钥。协议字段为 ewaybill_order_code。
        quality_inspect_type: 订单质检类型 2：生鲜类质检； 1：珠宝玉石类质检； 0：不需要； 不传递本字段表示不需要。
        quality_inspect_info: 质检信息，quality_inspect_type>0时返回。
        dropship_flag: 供货商代发标记。
        predict_delivery_time: 预计发货时间。
        delivery_time_type: 发货时效类型： 1: 正常发货； 2: 发货协商； 3: 发货报备. 4: 用户预约; 100: 用户预约暂不发货。
        intracity_delivery_flag: 同城发货标记。
        express_type: 物流履约方式，枚举值见ExpressType。
        sn_code_flag: SN码标记 1: 发货时需要传入SN码。
        sn_info: SN码信息。
    """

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
    """额外信息.

    Attributes:
        customer_notes: 用户备注。
        merchant_notes: 商家备注。
        confirm_receipt_time: 确认收货时间，包括用户主动确认收货和超时自动确认收货。
        finder_id: 视频号id。
        live_id: 直播id。
        order_scene: 下单场景。
        vip_order_session_id: 会员权益-session_id。
        commission_handling_progress: 用于判断分佣单是否已生成【0：未生成 1:已生成】。
        merchant_notes_tag_color: 商家备注颜色。
    """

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
    """优惠券信息.

    Attributes:
        user_coupon_id: 用户优惠券id。
    """

    user_coupon_id: Optional[Union[int, str]] = Field(None, description="用户优惠券id")


class GetOrderOrderOrderDetailCommissionInfos(BaseResponse):
    """分佣信息条目.

    Attributes:
        sku_id: 商品skuid。
        nickname: 分账方昵称。
        type: 分账方类型，0：达人【对应的可能为 finder_id，或者为 talent_id】，1：带货机构。
        status: 分账状态， 1：未结算，2：已结算。
        amount: 分账金额。
        finder_id: 达人视频号id。
        open_finder_id: 达人openfinderid。
        talent_id: 新带货达人 id。
        agency_id: 带货机构 id。
    """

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
    """分享员信息【已经下线的字段.

    Attributes:
        sharer_open_id: 分享员openid。协议字段为 sharer_openid。
        sharer_union_id: 分享员unionid。协议字段为 sharer_unionid。
        sharer_type: 分享员类型，0：普通分享员，1：店铺分享员。
        share_scene: 分享场景。
        handling_progress: 分享员数据是否已经解析完成【1:解析完成 0:解析中】。
    """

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
    """结算信息.

    Attributes:
        predict_commission_fee: 预计技术服务费，单位为分。
        commission_fee: 实际技术服务费，单位为分（未发起结算时本字段为空）。
        predict_wecoin_commission: 预计人气卡返佣金额，单位为分。
        wecoin_commission: 实际人气卡返佣金额，单位为分（未发起结算时本字段为空）。
        settle_time: 商家结算时间。
    """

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
    """分享员信息【已经下线条目.

    Attributes:
        sharer_open_id: 分享员openid。协议字段为 sharer_openid。
        sharer_union_id: 分享员unionid。协议字段为 sharer_unionid。
        sharer_type: 分享员类型，0：普通分享员，1：店铺分享员。
        share_scene: 分享场景。
        sku_id: 商品skuid。
        from_wecom: 是否来自企微分享。
    """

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
    """授权账号信息.

    Attributes:
        agent_finder_id: 授权视频号id。
        agent_finder_nickname: 授权视频号昵称。
    """

    agent_finder_id: Optional[str] = Field(None, description="授权视频号id")
    agent_finder_nickname: Optional[str] = Field(None, description="授权视频号昵称")


class GetOrderOrderOrderDetailSourceInfos(BaseResponse):
    """订单来源信息条目.

    Attributes:
        sku_id: 商品skuid。
        account_type: 带货账户类型，1：视频号，2：公众号，3：小程序，4：企业微信，5：带货达人，6：服务号，1000：带货机构。
        account_id: 带货账户id，如果带货账户类型是视频号，此id为视频号id; 如果带货类型为 公众号/小程序， 此id 为对应 公众号/小程序 的appid。
        sale_channel: 销售渠道， 0：关联账号，1：合作账号，100：联盟达人带货，101：联盟带货机构推广。
        account_nickname: 带货账户昵称。
        content_type: 带货内容类型，1：企微成员转发。
        content_id: 带货内容id，取决于带货内容类型（企微成员user_id）。
        promoter_head_supplier_id: 自营推客推广的带货机构id。
        original_id: 公众号/服务号 id，仅在account_type=2/6的情况下返回。
    """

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
    """订单退款信息.

    Attributes:
        refund_freight: 退还运费金额，礼物订单(is_present=true)可能存在。
    """

    refund_freight: Optional[JSONNumber] = Field(
        None, description="退还运费金额，礼物订单(is_present=true)可能存在"
    )


class GetOrderOrderOrderDetailGuideInfoWeComGuideInfos(BaseResponse):
    """企微导购信息条目.

    Attributes:
        sku_id: 商品skuid。
        corp_id: 企业ID。
        user_id: 企微用户ID。
        staff_id: 工号。
        share_time: 分享时间，秒级时间戳。
        remark: 备注信息。
        finder_nickname: 导购视频号昵称。
    """

    sku_id: Optional[str] = Field(None, description="商品skuid")
    corp_id: Optional[str] = Field(None, description="企业ID")
    user_id: Optional[str] = Field(None, description="企微用户ID")
    staff_id: Optional[str] = Field(None, description="工号")
    share_time: Optional[int] = Field(None, description="分享时间，秒级时间戳")
    remark: Optional[str] = Field(None, description="备注信息")
    finder_nickname: Optional[str] = Field(None, description="导购视频号昵称")


class GetOrderOrderOrderDetailGuideInfo(BaseResponse):
    """订单导购信息.

    Attributes:
        wecom_guide_infos: 企微导购信息。
    """

    wecom_guide_infos: Optional[
        list[GetOrderOrderOrderDetailGuideInfoWeComGuideInfos]
    ] = Field(None, description="企微导购信息")


class GetOrderOrderOrderDetail(BaseResponse):
    """订单详细数据信息.

    Attributes:
        product_infos: 商品列表。
        pay_info: 支付信息。
        price_info: 价格信息。
        delivery_info: 配送信息。
        ext_info: 额外信息。
        coupon_info: 优惠券信息。
        commission_infos: 分佣信息。
        sharer_info: 分享员信息【已经下线，不再维护】。
        settle_info: 结算信息。
        sku_sharer_infos: 分享员信息【已经下线，不再维护】。
        agent_info: 授权账号信息。
        source_infos: 订单来源信息。
        refund_info: 订单退款信息。
        greeting_card_info: 需代写的商品贺卡信息。
        custom_info: 商品定制信息。
        guide_info: 订单导购信息。
    """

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
    """售后单条目.

    Attributes:
        after_sale_order_id: 售后单ID。协议字段为 aftersale_order_id。
        status: 售后单状态(已废弃，请勿使用，售后信息请调用售后接口）)。
    """

    after_sale_order_id: Optional[Union[int, str]] = Field(
        None, alias="aftersale_order_id", description="售后单ID"
    )
    status: Optional[int] = Field(
        None, description="售后单状态(已废弃，请勿使用，售后信息请调用售后接口）"
    )


class GetOrderOrderAfterSaleDetail(BaseResponse):
    """售后信息.

    Attributes:
        after_sale_order_list: 售后单列表。协议字段为 aftersale_order_list。
        on_after_sale_order_cnt: 正在售后流程的售后单数。协议字段为 on_aftersale_order_cnt。
    """

    after_sale_order_list: Optional[
        list[GetOrderOrderAfterSaleDetailAfterSaleOrderList]
    ] = Field(None, alias="aftersale_order_list", description="售后单列表")
    on_after_sale_order_cnt: Optional[JSONNumber] = Field(
        None, alias="on_aftersale_order_cnt", description="正在售后流程的售后单数"
    )


class GetOrderOrderOrderPresentInfo(BaseResponse):
    """订单对应礼物单信息.

    Attributes:
        present_note: 礼物订单留言。
        present_giver_open_id: 礼物订单赠送者openid,仅送礼订单返回该字段。协议字段为 present_giver_openid。
        present_giver_union_id: 礼物订单赠送者在开放平台的唯一标识符，若当前微信小店已绑定到微信开放平台账号下，绑定成功后产生的订单会返回，详见UnionID 机制说明。协议字段为 present_giver_unionid。
        present_order_id_str: 礼物订单ID。
        present_send_type: 礼物单类型。
        is_b2c_free_present: 礼物单是否付款。
    """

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
    """同城单信息.

    Attributes:
        shop_id: 门店id。
        predict_arrive_start_time: 预计送达开始时间。
        predict_arrive_end_time: 预计送达结束时间。
        predict_arrive_time_type: 配送类型。
    """

    shop_id: Optional[str] = Field(None, description="门店id")
    predict_arrive_start_time: Optional[int] = Field(
        None, description="预计送达开始时间"
    )
    predict_arrive_end_time: Optional[int] = Field(None, description="预计送达结束时间")
    predict_arrive_time_type: Optional[int] = Field(None, description="配送类型")


class GetOrderOrderUserInfo(BaseResponse):
    """潮玩订单用户信息.

    Attributes:
        head_img_url: 头像图片链接。
        nickname: 用户昵称。
    """

    head_img_url: Optional[str] = Field(None, description="头像图片链接")
    nickname: Optional[JSONValue] = Field(None, description="用户昵称")


class GetOrderOrderRiskInfoRiskItems(BaseResponse):
    """订单风控信息条目.

    Attributes:
        risk_type: 风控类型。
        risk_status: 风控状态。
        risk_desc: 风控信息描述。
    """

    risk_type: Optional[int] = Field(None, description="风控类型")
    risk_status: Optional[int] = Field(None, description="风控状态")
    risk_desc: Optional[str] = Field(None, description="风控信息描述")


class GetOrderOrderRiskInfo(BaseResponse):
    """订单风控信息.

    Attributes:
        risk_items: 订单风控信息列表。
    """

    risk_items: Optional[list[GetOrderOrderRiskInfoRiskItems]] = Field(
        None, description="订单风控信息列表"
    )


class GetOrderOrder(BaseResponse):
    """订单结构的字段.

    Attributes:
        order_id: 订单ID。
        create_time: 创建时间，秒级时间戳。
        update_time: 更新时间，秒级时间戳。
        status: 订单状态。
        order_detail: 订单详细数据信息。
        after_sale_detail: 售后信息。协议字段为 aftersale_detail。
        open_id: 订单归属人身份标识，在自购场景为支付者（买家），在礼物场景为收礼者。协议字段为 openid。
        union_id: 订单归属人在开放平台的唯一标识符。协议字段为 unionid。
        is_present: 是否礼物订单。
        present_order_id: 礼物id【废弃】。
        present_note: 礼物订单留言。
        present_giver_open_id: 礼物订单赠送者openid,仅送礼订单返回该字段。协议字段为 present_giver_openid。
        present_giver_union_id: 礼物订单赠送者在开放平台的唯一标识符，若当前微信小店已绑定到微信开放平台账号下，绑定成功后产生的订单会返回，详见UnionID 机制说明。协议字段为 present_giver_unionid。
        present_order_id_str: 礼物订单ID。
        present_send_type: 礼物单类型。
        order_present_info: 订单对应礼物单信息。
        is_flash_sale_order: 是否闪购订单。
        intra_city_order_info: 同城单信息。
        voucher_order_status: 本地生活订单预约状态。
        user_info: 潮玩订单用户信息。
        risk_info: 订单风控信息。
    """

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
    """获取订单详情的响应数据.

    Attributes:
        order: 订单结构。
    """

    order: Optional[GetOrderOrder] = Field(None, description="订单结构")


class SearchOrderResponse(BaseResponse):
    """按条件搜索小店订单的响应数据.

    Attributes:
        order_id_list: 订单号列表。
        next_key: 分页参数，下一个页请求回传。
        has_more: 是否还有下一页, true:有下一页。
        orders: 订单列表。
    """

    order_id_list: Optional[list[JSONValue]] = Field(None, description="订单号列表")
    next_key: Optional[str] = Field(None, description="分页参数，下一个页请求回传")
    has_more: Optional[bool] = Field(None, description="是否还有下一页, true:有下一页")
    orders: Optional[list[str]] = Field(None, description="订单列表")


class GetPresentSubOrderResponse(BaseResponse):
    """获取礼物单的子单列表的响应数据.

    Attributes:
        order_ids: 订单号列表。
    """

    order_ids: Optional[list[str]] = Field(None, description="订单号列表")


class GetPreShipmentChangeSkuWaitHandleListResponse(BaseResponse):
    """获取所有待发货前更换sku待处理请求的响应数据.

    Attributes:
        order_ids: 等待商家处理的换款请求订单id。
    """

    order_ids: Optional[list[str]] = Field(
        None, description="等待商家处理的换款请求订单id"
    )


class DecodeSensitiveInfoAddressInfo(BaseResponse):
    """收货信息.

    Attributes:
        user_name: 收货人姓名。
        postal_code: 邮编。
        province_name: 省份。
        city_name: 城市。
        county_name: 区。
        detail_info: 详细地址。
        national_code: 国家码。
        tel_number: 联系方式，如果使用了虚拟号，该字段为脱敏电话号码。
        house_number: 门牌号码。
        virtual_order_tel_number: 虚拟发货订单联系方式，在发货方式为无需快递(deliver_method=1)时返回。
    """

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
    """虚拟号信息.

    Attributes:
        virtual_number: 虚拟号，实名认证后可拨打。
        extension: 分机号，需实名认证后可拨打。
        expiration: 过期时间戳。
    """

    virtual_number: Optional[str] = Field(None, description="虚拟号，实名认证后可拨打")
    extension: Optional[str] = Field(None, description="分机号，需实名认证后可拨打")
    expiration: Optional[int] = Field(None, description="过期时间戳")


class DecodeSensitiveInfoResponse(BaseResponse):
    """解密订单中的详细收货信息的响应数据.

    Attributes:
        address_info: 收货信息。
        virtual_number_info: 虚拟号信息。
    """

    address_info: Optional[DecodeSensitiveInfoAddressInfo] = Field(
        None, description="收货信息"
    )
    virtual_number_info: Optional[DecodeSensitiveInfoVirtualNumberInfo] = Field(
        None, description="虚拟号信息"
    )


class GetRealNumberViewAuditResponse(BaseResponse):
    """查看订单真实号审核状态的响应数据.

    Attributes:
        apply_time: 申请时间。
        audit_state: 审核状态 1 审核中 2 审核拒绝 3 审核通过。
        apply_reason: 申请原因。
        task_id: 申请id。
    """

    apply_time: Optional[int] = Field(None, description="申请时间")
    audit_state: Optional[JSONNumber] = Field(
        None, description="审核状态 1 审核中 2 审核拒绝 3 审核通过"
    )
    apply_reason: Optional[str] = Field(None, description="申请原因")
    task_id: Optional[int] = Field(None, description="申请id")


class ApplyVirtualNumberAgainResponse(BaseResponse):
    """为订单重新申请虚拟号码的响应数据.

    Attributes:
        virtual_number: 虚拟号。
        extension: 分机号。
        apply_quota: 剩余申请次数。
    """

    virtual_number: Optional[str] = Field(None, description="虚拟号")
    extension: Optional[str] = Field(None, description="分机号")
    apply_quota: Optional[int] = Field(None, description="剩余申请次数")


class DelayVirtualNumberResponse(BaseResponse):
    """延长订单虚拟号的有效期的响应数据.

    Attributes:
        expiration: 过期时间，秒级时间戳。
        available_extend_num: 可延期次数。
    """

    expiration: Optional[int] = Field(None, description="过期时间，秒级时间戳")
    available_extend_num: Optional[int] = Field(None, description="可延期次数")


class PrivateNumberAddPhoneResponse(BaseResponse):
    """添加待认证的手机号的响应数据.

    Attributes:
        qr_code_url: 认证链接，获取认证链接后在手机上打开进入运营商的页面进行实名认证。协议字段为 qrcode_url。
        status: 认证状态。1=认证成功，2=认证失败，3=运营商审核中。
    """

    qr_code_url: Optional[str] = Field(
        None,
        alias="qrcode_url",
        description="认证链接，获取认证链接后在手机上打开进入运营商的页面进行实名认证",
    )
    status: Optional[int] = Field(
        None, description="认证状态。1=认证成功，2=认证失败，3=运营商审核中"
    )


class PrivateNumberGetShopPhoneResponse(BaseResponse):
    """获取小店手机号认证状态的响应数据.

    Attributes:
        status: 认证状态。
        fail_reason: 审核失败原因。
    """

    status: Optional[int] = Field(None, description="认证状态")
    fail_reason: Optional[str] = Field(None, description="审核失败原因")


class QueryDeliveryNegotiationNegotiationList(BaseResponse):
    """协商结果条目.

    Attributes:
        order_id: 订单ID。
        original_delivery_time: 原发货时间(s)。
        predict_delivery_time: 预计发货时间(s)。
        state: 状态。
        reason: 理由。
        remark: 备注。
        deadline: 截止处理时间(s)。
        create_time: 申请时间。
        update_time: 更新时间。
    """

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
    """获取发货协商结果的响应数据.

    Attributes:
        negotiation_list: 协商结果列表。
    """

    negotiation_list: Optional[list[QueryDeliveryNegotiationNegotiationList]] = Field(
        None, description="协商结果列表"
    )


class PullShopUserBookingListRecordList(BaseResponse):
    """记录条目.

    Attributes:
        order_id: 订单ID。
        booking_type: 预约类型 1=指定时间发货 2=暂不发货。
        booking_predict_time: 用户预约的发货时间。
        original_delivery_time: 原承诺发货时间。
        order_create_time: 订单创建时间。
        create_time: 用户预约时间。
        update_time: 记录更新时间。
    """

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
    """获取用户预约发货列表的响应数据.

    Attributes:
        record_list: 记录列表。
        next_page: 下一页标识。
        total: 记录总数。
    """

    record_list: Optional[list[PullShopUserBookingListRecordList]] = Field(
        None, description="记录列表"
    )
    next_page: Optional[PullShopUserBookingListNextPage] = Field(
        None, description="下一页标识"
    )
    total: Optional[int] = Field(None, ge=0, description="记录总数")


class SetBlindBoxItemFailItemList(BaseResponse):
    """设置失败的盲盒款式列表的字段.

    Attributes:
        product_id: 商品id。
        sku_id: 商品skuid。
        item_unique_id: 某件商品的常量编号。
        err_code: 错误码。协议字段为 errcode。
        err_msg: 错误信息。协议字段为 errmsg。
    """

    product_id: Optional[str] = Field(None, description="商品id")
    sku_id: Optional[str] = Field(None, description="商品skuid")
    item_unique_id: Optional[str] = Field(None, description="某件商品的常量编号")
    err_code: Optional[Union[int, str]] = Field(
        None, alias="errcode", description="错误码"
    )
    err_msg: Optional[str] = Field(None, alias="errmsg", description="错误信息")


class SetBlindBoxItemResponse(BaseResponse):
    """设置潮玩订单盲盒款式的响应数据.

    Attributes:
        fail_item_list: 设置失败的盲盒款式列表。
    """

    fail_item_list: Optional[SetBlindBoxItemFailItemList] = Field(
        None, description="设置失败的盲盒款式列表"
    )


def _numeric_order_id(value: object) -> object:
    """转换数字形式的订单号.

    Args:
        value (object): 微信返回的订单号。

    Returns:
        object: 转换后的订单号，非数字输入保留原值。
    """
    if isinstance(value, str) and value.isascii() and value.isdecimal():
        return int(value)
    return value


# The list returns decimal strings; these update endpoints specify a JSON number.
NumericOrderId = Annotated[int, BeforeValidator(_numeric_order_id)]


class OrderTimeRange(RequestFields, total=False):
    """订单创建时间范围的字段.

    Attributes:
        start_time: 开始时间。
        end_time: 结束时间。
    """

    start_time: Required[int]
    end_time: Required[int]


class GetOrderListRequest(BaseRequest):
    """获取订单列表的请求参数.

    Attributes:
        create_time_range: 订单创建时间范围，时间范围至少填一个。
        update_time_range: 订单更新时间范围，时间范围至少填一个。
        status: 订单状态，具体枚举值请参考下文。
        open_id: 买家身份标识，可通过 订单下单通知、订单通知：合作帐号小程序 获取。协议字段为 openid。
        page_size: 每页数量(不超过100)。
        next_key: 分页参数，上一页请求返回。
    """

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
        """校验订单查询的时间区间.

        Returns:
            通过校验的 GetOrderListRequest 实例。
        """
        if self.create_time_range is None and self.update_time_range is None:
            raise ValueError("Provide create_time_range or update_time_range")
        for period in (self.create_time_range, self.update_time_range):
            if period is not None:
                check_timestamp_span(
                    period["start_time"], period["end_time"], 7 * 86400
                )
        return self


class GetOrderRequest(BaseRequest):
    """获取订单详情的请求参数.

    Attributes:
        order_id: 订单 ID，可通过 获取订单列表 接口获取。
    """

    order_id: str = Field(description="订单 ID，可通过 获取订单列表 接口获取。")


class SearchOrderRequest(BaseRequest):
    """按条件搜索小店订单的请求参数.

    Attributes:
        search_condition: 搜索条件，备注：搜索条件下的参数必须至少设置一个字段，否则接口报错。
        on_after_sale_order_exist: 售后筛选：省略查全部订单，0 查无进行中售后的订单，1 查至少有一笔进行中售后的订单。协议字段为 on_aftersale_order_exist。
        status: 订单状态。
        page_size: 每页数量(不超过100)。
        next_key: 分页参数，上一页请求返回。
    """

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
    """修改订单价格的请求参数.

    Attributes:
        order_id: 订单id，可通过获取订单列表接口获取。
        change_order_infos: 商品信息。
        change_express: 是否修改运费。
        express_fee: 修改后的运费价格（change_express=true时要指定，不填默认为0），以分为单位。
    """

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
        """补充订单改价时的默认运费.

        Returns:
            通过校验的 ChangeOrderPriceRequest 实例。
        """
        if self.express_fee is None and self.change_express:
            self.express_fee = 0
        return self


class ChangeMerchantNotesRequest(BaseRequest):
    """修改订单备注的请求参数.

    Attributes:
        order_id: 订单id，可通过获取订单列表接口获取。
        merchant_notes: 备注内容。
        merchant_notes_tag_color: 商家备注标签颜色。
    """

    order_id: str = Field(description="订单id，可通过获取订单列表接口获取。")
    merchant_notes: str = Field(description="备注内容。")
    merchant_notes_tag_color: Optional[int] = Field(
        None, description="商家备注标签颜色。"
    )


class ChangeOrderAddressRequest(BaseRequest):
    """修改订单地址的请求参数.

    Attributes:
        order_id: 订单id，可通过获取订单列表接口获取。
        user_address: 新地址。
    """

    order_id: NumericOrderId = Field(description="订单id，可通过获取订单列表接口获取。")
    user_address: RequestObject[UserAddressFields] = Field(description="新地址。")


class ChangeDeliveryInfoRequest(BaseRequest):
    """修改物流信息的请求参数.

    Attributes:
        order_id: 订单id，可通过获取订单列表接口获取。
        delivery_list: 整单物流信息，不支持拆单。
        change_infos: 更新包裹物流信息，支持拆单。
    """

    order_id: NumericOrderId = Field(description="订单id，可通过获取订单列表接口获取。")
    delivery_list: Optional[List[RequestObject[DeliveryListFields]]] = Field(
        None, description="整单物流信息，不支持拆单。"
    )
    change_infos: Optional[List[RequestObject[ChangeInfosFields]]] = Field(
        None, description="更新包裹物流信息，支持拆单。"
    )


class AcceptOrderAddressModifyApplyRequest(BaseRequest):
    """同意用户修改收货地址申请的请求参数.

    Attributes:
        order_id: 订单id，可通过获取订单列表接口获取。
    """

    order_id: str = Field(description="订单id，可通过获取订单列表接口获取。")


class RejectOrderAddressModifyApplyRequest(BaseRequest):
    """拒绝用户修改收货地址申请的请求参数.

    Attributes:
        order_id: 订单 ID，可通过 获取订单列表 接口获取。
    """

    order_id: str = Field(description="订单 ID，可通过 获取订单列表 接口获取。")


class SubmitFreshInspectInfoRequest(BaseRequest):
    """上传生鲜质检信息的请求参数.

    Attributes:
        order_id: 订单id。
        audit_items: 审核项。
    """

    order_id: str = Field(description="订单id。")
    audit_items: List[RequestObject[AuditItemsFields]] = Field(description="审核项。")


class PresentNoteRequest(BaseRequest):
    """为礼物订单添加备注的请求参数.

    Attributes:
        present_order_id: 礼物订单ID。
        notes: 礼物订单备注信息。
    """

    present_order_id: str = Field(description="礼物订单ID。")
    notes: str = Field(description="礼物订单备注信息。")


class GetPresentSubOrderRequest(BaseRequest):
    """获取礼物单的子单列表的请求参数.

    Attributes:
        present_order_id: 礼物单号。
    """

    present_order_id: str = Field(description="礼物单号。")


class GetPreShipmentChangeSkuWaitHandleListRequest(BaseRequest):
    """获取所有待发货前更换sku待处理请求的请求参数.

    Attributes:
        page: 分页参数。
        page_size: 每一页需要展示的条数。
    """

    page: int = Field(description="分页参数。")
    page_size: int = Field(description="每一页需要展示的条数。")


class ApprovePreShipmentChangeSkuRequest(BaseRequest):
    """同意待发货前更换sku请求的请求参数.

    Attributes:
        order_id: 订单id。
    """

    order_id: str = Field(description="订单id。")


class RejectPreShipmentChangeSkuRequest(BaseRequest):
    """拒绝待发货前更换sku请求的请求参数.

    Attributes:
        order_id: 订单id。
    """

    order_id: str = Field(description="订单id。")


class DecodeSensitiveInfoRequest(BaseRequest):
    """解密订单中的详细收货信息的请求参数.

    Attributes:
        order_id: 订单 id。
    """

    order_id: str = Field(description="订单 id。")


class ApplyRealNumberRequest(BaseRequest):
    """申请查看订单真实号码的请求参数.

    Attributes:
        order_id: 订单号。
        apply_type: 申请原因枚举值。
        apply_reason: 申请原因。
        pic_media_ids: 申请原因图片证明， 1-5 张。
    """

    order_id: str = Field(description="订单号。")
    apply_type: int = Field(description="申请原因枚举值。")
    apply_reason: str = Field(description="申请原因。")
    pic_media_ids: List[JSONValue] = Field(
        min_length=1, max_length=5, description="申请原因图片证明， 1-5 张。"
    )


class GetRealNumberViewAuditRequest(BaseRequest):
    """查看订单真实号审核状态的请求参数.

    Attributes:
        order_id: 订单号。
    """

    order_id: str = Field(description="订单号。")


class ApplyVirtualNumberAgainRequest(BaseRequest):
    """为订单重新申请虚拟号码的请求参数.

    Attributes:
        order_id: 订单号。
    """

    order_id: str = Field(description="订单号。")


class DelayVirtualNumberRequest(BaseRequest):
    """延长订单虚拟号的有效期的请求参数.

    Attributes:
        order_id: 订单号，19位数字字符串。
        has_delay_times: 当前已延期次数，可通过获取订单详情接口拿到，不填默认为 0。
    """

    order_id: str = Field(
        min_length=19, max_length=19, description="订单号，19位数字字符串。"
    )
    has_delay_times: Optional[int] = Field(
        0, description="当前已延期次数，可通过获取订单详情接口拿到，不填默认为 0。"
    )


class PrivateNumberAddPhoneRequest(BaseRequest):
    """添加待认证的手机号的请求参数.

    Attributes:
        mobile: 待认证的手机号。
        verify_code: 通过获取短信验证码接口获取的短信验证码。
        wx_username: 小店成员的微信号。协议字段为 wxusername。
    """

    mobile: str = Field(description="待认证的手机号。")
    verify_code: str = Field(description="通过获取短信验证码接口获取的短信验证码。")
    wx_username: str = Field(alias="wxusername", description="小店成员的微信号。")


class PrivateNumberSendVerifyCodeRequest(BaseRequest):
    """获取短信验证码的请求参数.

    Attributes:
        mobile: 需要实名认证的手机号。
    """

    mobile: str = Field(description="需要实名认证的手机号。")


class PrivateNumberGetShopPhoneRequest(BaseRequest):
    """获取小店手机号认证状态的请求参数.

    Attributes:
        mobile: 用于查询的手机号。
    """

    mobile: str = Field(description="用于查询的手机号。")


class SubmitDeliveryNegotiationRequest(BaseRequest):
    """提交发货协商申请的请求参数.

    Attributes:
        order_id: 订单ID。
        predict_delivery_time: 预计发货时间(秒级时间戳)。
        reason: 协商原因。
        remark: 备注。
    """

    order_id: str = Field(description="订单ID。")
    predict_delivery_time: int = Field(description="预计发货时间(秒级时间戳)。")
    reason: int = Field(description="协商原因。")
    remark: Optional[str] = Field(None, description="备注。")


class QueryDeliveryNegotiationRequest(BaseRequest):
    """获取发货协商结果的请求参数.

    Attributes:
        order_id_list: 订单ID数组。
    """

    order_id_list: List[int] = Field(description="订单ID数组。")


class PullShopUserBookingListRequest(BaseRequest):
    """获取用户预约发货列表的请求参数.

    Attributes:
        order_id_list: 订单ID数组。
        booking_type: 用户预约类型。
        time_range_order_create: 下单时间范围（间隔不超过7天）。
        time_range_booking_predict: 预约发货时间范围（间隔不超过7天）。
        page_info: 页码信息。
    """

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
        """校验预约查询的时间范围.

        Returns:
            通过校验的 PullShopUserBookingListRequest 实例。
        """
        for period in (self.time_range_order_create, self.time_range_booking_predict):
            start, end = period.get("start_time"), period.get("end_time")
            if start is not None and end is not None:
                check_timestamp_span(start, end, 7 * 24 * 3600)
        return self


class SetBlindBoxItemRequest(BaseRequest):
    """设置潮玩订单盲盒款式的请求参数.

    Attributes:
        order_id: 订单号。
        item_list: 回传的盲盒款式列表。
    """

    order_id: str = Field(description="订单号。")
    item_list: Union[
        RequestObject[ItemListFields], List[RequestObject[ItemListFields]]
    ] = Field(description="回传的盲盒款式列表。")
