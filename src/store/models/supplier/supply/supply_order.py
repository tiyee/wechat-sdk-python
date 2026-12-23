"""微信小店供货订单的数据模型."""

from typing import Optional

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
from ._shared import (
    SupplyOrderGetSupplyOrderSupplyOrderDetailProductInfosSkuAttrs,
)


class CreateTimeRangeFields(RequestFields, total=False):
    """供货单创建时间范围的字段.

    Attributes:
        start_time: 开始时间。
        end_time: 结束时间。
    """

    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]


class PageInfoFields(RequestFields, total=False):
    """分页参数.

    Attributes:
        offset: 分页偏移量。
        limit: 每页返回数量上限。
        next_key: 下一页查询键。
    """

    offset: Optional[JSONNumber]
    limit: Optional[JSONNumber]
    next_key: Optional[str]


class UpdateTimeRangeFields(RequestFields, total=False):
    """供货单更新时间范围的字段.

    Attributes:
        start_time: 开始时间。
        end_time: 结束时间。
    """

    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]


class OrderCreateTimeRangeFields(RequestFields, total=False):
    """订单创建时间范围.

    Attributes:
        start_time: 开始时间。
        end_time: 结束时间。
    """

    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]


class SearchConditionFields(RequestFields, total=False):
    """搜索条件的字段.

    Attributes:
        order_id: 订单号，非必填，可根据订单号反查供货单。
        shop_appid: 店铺 AppID。
        status: 供货单状态，100 待发货、199 部分发货、200 已发货、300 已取消、400 已完成。
        create_time_range: 创建时间范围。
        waybill_id: 运单号。
        order_create_time_range: 订单创建时间范围。
        product_code: 商品编码。
        spu_name: SPU 名称。
        shop_appname: 店铺名称。
        merchant_notes: 商户备注。
        update_time_range: 更新时间区间。
    """

    order_id: Optional[JSONNumber]
    shop_appid: Optional[str]
    status: Optional[JSONNumber]
    create_time_range: Optional[CreateTimeRangeFields]
    waybill_id: Optional[str]
    order_create_time_range: Optional[OrderCreateTimeRangeFields]
    product_code: Optional[str]
    spu_name: Optional[str]
    shop_appname: Optional[str]
    merchant_notes: Optional[str]
    update_time_range: Optional[UpdateTimeRangeFields]


class SupplyOrderListNextPage(BaseResponse):
    """分页参数.

    Attributes:
        offset: 分页偏移量。
        limit: 每页返回的记录数。
        next_key: 下一页查询游标。
    """

    offset: Optional[int] = Field(None, description="分页偏移量")
    limit: Optional[int] = Field(None, description="每页返回的记录数")
    next_key: Optional[str] = Field(None, description="下一页查询游标")


class SupplyOrderListResponse(BaseResponse):
    """获取供货单列表的响应数据.

    Attributes:
        supply_order_id_list: 供货单号列表。
        next_page: 分页参数，下一页请求返回。
        total: 总数。
        has_more: 是否还有下一页, true:有下一页。
    """

    supply_order_id_list: Optional[list[str]] = Field(None, description="供货单号列表")
    next_page: Optional[SupplyOrderListNextPage] = Field(
        None, description="分页参数，下一页请求返回"
    )
    total: Optional[int] = Field(None, description="总数")
    has_more: Optional[bool] = Field(None, description="是否还有下一页, true:有下一页")


class SupplyOrderGetSupplyOrderSupplyOrderDetailProductInfosSkuDeliverInfo(
    BaseResponse
):
    """货品发货信息.

    Attributes:
        stock_type: 商品发货类型：0：现货，1：全款预售。
        predict_delivery_time: 预计发货时间(stock_type=1时返回该字段)。
        full_payment_presale_delivery_type: 预售类型(stock_type=1时返回该字段)，枚举值请参考下文。
    """

    stock_type: Optional[int] = Field(
        None, description="商品发货类型：0：现货，1：全款预售"
    )
    predict_delivery_time: Optional[int] = Field(
        None, description="预计发货时间(stock_type=1时返回该字段)"
    )
    full_payment_presale_delivery_type: Optional[int] = Field(
        None, description="预售类型(stock_type=1时返回该字段)，枚举值请参考下文"
    )


class SupplyOrderGetSupplyOrderSupplyOrderDetailProductInfosSupplyOrderProductInfo(
    BaseResponse
):
    """供货信息.

    Attributes:
        supply_order_id: 供货单号。
        delivery_status: 发货状态，枚举值见下。
        after_sale_status: 售后状态，枚举值见下。协议字段为 aftersale_status。
        cancel_time: 取消原因，枚举值见下。
        cancel_scene: 取消场景。
        preshipment_change_sku_state: 换sku。
        supply_price: 供货价（单价）。
    """

    supply_order_id: Optional[str] = Field(None, description="供货单号")
    delivery_status: Optional[int] = Field(None, description="发货状态，枚举值见下")
    after_sale_status: Optional[int] = Field(
        None, alias="aftersale_status", description="售后状态，枚举值见下"
    )
    cancel_time: Optional[int] = Field(None, description="取消原因，枚举值见下")
    cancel_scene: Optional[JSONNumber] = Field(None, description="取消场景")
    preshipment_change_sku_state: Optional[JSONNumber] = Field(
        None, description="换sku"
    )
    supply_price: Optional[int] = Field(None, description="供货价（单价）")


class SupplyOrderGetSupplyOrderSupplyOrderDetailProductInfosSupplyProductInfo(
    BaseResponse
):
    """供货商品信息.

    Attributes:
        supply_order_id: 供货订单号。
        delivery_status: 配送状态。
        after_sale_status: 售后状态。协议字段为 aftersale_status。
        cancel_time: 取消时间。
        cancel_scene: 取消场景。
        preshipment_change_sku_state: 发货前换规格状态。
    """

    supply_order_id: Optional[str] = Field(None, description="供货订单号")
    delivery_status: Optional[int] = Field(None, description="配送状态")
    after_sale_status: Optional[int] = Field(
        None, alias="aftersale_status", description="售后状态"
    )
    cancel_time: Optional[int] = Field(None, description="取消时间")
    cancel_scene: Optional[int] = Field(None, description="取消场景")
    preshipment_change_sku_state: Optional[int] = Field(
        None, description="发货前换规格状态"
    )


class SupplyOrderGetSupplyOrderSupplyOrderDetailProductInfos(BaseResponse):
    """货品信息条目.

    Attributes:
        product_id: 货品spuid。
        sku_id: 货品skuid。
        thumb_img: sku小图。
        sku_cnt: sku数量。
        title: 货品标题。
        sku_code: 货品编码。
        sku_attrs: sku属性/款式信息。
        out_product_id: 货品外部spuid。
        out_sku_id: 货品外部skuid。
        sku_deliver_info: 货品发货信息。
        delivery_deadline: 货品发货时效，超时此时间未发货即为发货超时。
        product_unique_id: 货品常量编号，订单内商品唯一标识，下单后不会发生变化，可用于判断货品是否更换款式。
        supply_order_product_info: 供货信息。
        sale_price: 销售价。
        on_after_sale_sku_cnt: 售后处理中的商品件数。协议字段为 on_aftersale_sku_cnt。
        finish_after_sale_sku_cnt: 已完成售后的商品件数。协议字段为 finish_aftersale_sku_cnt。
        market_price: 市场价。
        real_price: 实际价格。
        is_discounted: 是否有优惠。
        estimate_price: 预估价格。
        is_change_price: 是否已改价。
        change_price: 改价金额。
        out_warehouse_id: 商户侧仓库标识。
        extra_service: 附加服务。
        use_deduction: 是否使用抵扣。
        deduction_price: 抵扣金额。
        voucher_list: 优惠券列表。
        order_product_coupon_info_list: 订单商品的优惠券明细。
        voucher_product_type: 券商品类型。
        package_sku_list: 包裹内的商品规格列表。
        merchant_discounted_price: 商户优惠金额。
        platform_discounted_price: 平台优惠金额。
        finder_discounted_price: 视频号优惠金额。
        is_free_gift: 是否为赠品。
        vip_discounted_price: 会员优惠金额。
        change_sku_info: 更换商品规格的信息。
        free_gift_info: 赠品信息。
        bulk_buy_discounted_price: 团购优惠金额。协议字段为 bulkbuy_discounted_price。
        national_subsidy_discounted_price: 国补优惠金额。
        supply_product_info: 供货商品信息。
    """

    product_id: Optional[str] = Field(None, description="货品spuid")
    sku_id: Optional[str] = Field(None, description="货品skuid")
    thumb_img: Optional[str] = Field(None, description="sku小图")
    sku_cnt: Optional[int] = Field(None, description="sku数量")
    title: Optional[str] = Field(None, description="货品标题")
    sku_code: Optional[str] = Field(None, description="货品编码")
    sku_attrs: Optional[
        list[SupplyOrderGetSupplyOrderSupplyOrderDetailProductInfosSkuAttrs]
    ] = Field(None, description="sku属性/款式信息")
    out_product_id: Optional[str] = Field(None, description="货品外部spuid")
    out_sku_id: Optional[str] = Field(None, description="货品外部skuid")
    sku_deliver_info: Optional[
        SupplyOrderGetSupplyOrderSupplyOrderDetailProductInfosSkuDeliverInfo
    ] = Field(None, description="货品发货信息")
    delivery_deadline: Optional[JSONNumber] = Field(
        None, description="货品发货时效，超时此时间未发货即为发货超时"
    )
    product_unique_id: Optional[str] = Field(
        None,
        description="货品常量编号，订单内商品唯一标识，下单后不会发生变化，可用于判断货品是否更换款式",
    )
    supply_order_product_info: Optional[
        SupplyOrderGetSupplyOrderSupplyOrderDetailProductInfosSupplyOrderProductInfo
    ] = Field(None, description="供货信息")
    sale_price: Optional[int] = Field(None, description="销售价")
    on_after_sale_sku_cnt: Optional[int] = Field(
        None, alias="on_aftersale_sku_cnt", description="售后处理中的商品件数"
    )
    finish_after_sale_sku_cnt: Optional[int] = Field(
        None, alias="finish_aftersale_sku_cnt", description="已完成售后的商品件数"
    )
    market_price: Optional[int] = Field(None, description="市场价")
    real_price: Optional[int] = Field(None, description="实际价格")
    is_discounted: Optional[bool] = Field(None, description="是否有优惠")
    estimate_price: Optional[int] = Field(None, description="预估价格")
    is_change_price: Optional[bool] = Field(None, description="是否已改价")
    change_price: Optional[int] = Field(None, description="改价金额")
    out_warehouse_id: Optional[str] = Field(None, description="商户侧仓库标识")
    extra_service: Optional[dict[str, JSONValue]] = Field(None, description="附加服务")
    use_deduction: Optional[bool] = Field(None, description="是否使用抵扣")
    deduction_price: Optional[int] = Field(None, description="抵扣金额")
    voucher_list: Optional[list[dict[str, JSONValue]]] = Field(
        None, description="优惠券列表"
    )
    order_product_coupon_info_list: Optional[list[dict[str, JSONValue]]] = Field(
        None, description="订单商品的优惠券明细"
    )
    voucher_product_type: Optional[int] = Field(None, description="券商品类型")
    package_sku_list: Optional[list[dict[str, JSONValue]]] = Field(
        None, description="包裹内的商品规格列表"
    )
    merchant_discounted_price: Optional[int] = Field(None, description="商户优惠金额")
    platform_discounted_price: Optional[int] = Field(None, description="平台优惠金额")
    finder_discounted_price: Optional[int] = Field(None, description="视频号优惠金额")
    is_free_gift: Optional[int] = Field(None, description="是否为赠品")
    vip_discounted_price: Optional[int] = Field(None, description="会员优惠金额")
    change_sku_info: Optional[dict[str, JSONValue]] = Field(
        None, description="更换商品规格的信息"
    )
    free_gift_info: Optional[dict[str, JSONValue]] = Field(None, description="赠品信息")
    bulk_buy_discounted_price: Optional[int] = Field(
        None, alias="bulkbuy_discounted_price", description="团购优惠金额"
    )
    national_subsidy_discounted_price: Optional[int] = Field(
        None, description="国补优惠金额"
    )
    supply_product_info: Optional[
        SupplyOrderGetSupplyOrderSupplyOrderDetailProductInfosSupplyProductInfo
    ] = Field(None, description="供货商品信息")


class SupplyOrderGetSupplyOrderSupplyOrderDetailPriceInfo(BaseResponse):
    """价格信息条目.

    Attributes:
        supply_total_price: 供货单总价（货品单价 X 货品数量 + 运费），单位为分。
    """

    supply_total_price: Optional[int] = Field(
        None, description="供货单总价（货品单价 X 货品数量 + 运费），单位为分"
    )


class SupplyOrderGetSupplyOrderSupplyOrderDetailDeliveryInfoAddressInfoTelNumberExtInfo(
    BaseResponse
):
    """额外的联系方式信息.

    Attributes:
        real_tel_number: 脱敏手机号。
        virtual_tel_number: 完整的虚拟号码。
        get_virtual_tel_cnt: 主动兑换虚拟号码次数。
        virtual_tel_expire_time: 主动兑换的虚拟号码过期时间。
        has_delay_times: 已延期次数。
    """

    real_tel_number: Optional[str] = Field(None, description="脱敏手机号")
    virtual_tel_number: Optional[str] = Field(None, description="完整的虚拟号码")
    get_virtual_tel_cnt: Optional[int] = Field(None, description="主动兑换虚拟号码次数")
    virtual_tel_expire_time: Optional[int] = Field(
        None, description="主动兑换的虚拟号码过期时间"
    )
    has_delay_times: Optional[int] = Field(None, description="已延期次数")


class SupplyOrderGetSupplyOrderSupplyOrderDetailDeliveryInfoAddressInfo(BaseResponse):
    """地址信息.

    Attributes:
        user_name: 收货人姓名。
        postal_code: 邮编。
        province_name: 省份。
        city_name: 城市。
        county_name: 区。
        detail_info: 详细地址。
        tel_number: 联系方式。
        house_number: 门牌号码。
        virtual_order_tel_number: 虚拟发货订单联系方式(deliver_method=1时返回)。
        tel_number_ext_info: 额外的联系方式信息（虚拟号码相关）。
        use_tel_number: 0：不使用虚拟号码，1：使用虚拟号码。
        hash_code: 标识当前店铺下一个唯一的用户收货地址。
        national_code: 地址对应的行政区划代码。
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
        None, description="虚拟发货订单联系方式(deliver_method=1时返回)"
    )
    tel_number_ext_info: Optional[
        SupplyOrderGetSupplyOrderSupplyOrderDetailDeliveryInfoAddressInfoTelNumberExtInfo
    ] = Field(None, description="额外的联系方式信息（虚拟号码相关）")
    use_tel_number: Optional[JSONNumber] = Field(
        None, description="0：不使用虚拟号码，1：使用虚拟号码"
    )
    hash_code: Optional[str] = Field(
        None, description="标识当前店铺下一个唯一的用户收货地址"
    )
    national_code: Optional[str] = Field(None, description="地址对应的行政区划代码")


class SupplyOrderGetSupplyOrderSupplyOrderDetailDeliveryInfoDeliveryProductInfoProductInfos(
    BaseResponse
):
    """包裹中商品信息条目.

    Attributes:
        product_id: 商品spuid。
        sku_id: 商品skuid。
        product_cnt: 商品数量。
    """

    product_id: Optional[int] = Field(None, description="商品spuid")
    sku_id: Optional[int] = Field(None, description="商品skuid")
    product_cnt: Optional[int] = Field(None, description="商品数量")


class SupplyOrderGetSupplyOrderSupplyOrderDetailDeliveryInfoDeliveryProductInfoDeliveryAddress(
    BaseResponse
):
    """收货地址的字段.

    Attributes:
        user_name: 用户名称。
        postal_code: 邮政编码。
        province_name: 省份名称。
        city_name: 城市名称。
        county_name: 区县名称。
        detail_info: 详细信息。
        national_code: 地址对应的行政区划代码。
        tel_number: 联系电话。
        house_number: 门牌号。
        virtual_order_tel_number: 虚拟订单联系电话。
        tel_number_ext_info: 电话号码附加信息。
        use_tel_number: 使用的电话号码。
        hash_code: 哈希值。
    """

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
        SupplyOrderGetSupplyOrderSupplyOrderDetailDeliveryInfoAddressInfoTelNumberExtInfo
    ] = Field(None, description="电话号码附加信息")
    use_tel_number: Optional[int] = Field(None, description="使用的电话号码")
    hash_code: Optional[str] = Field(None, description="哈希值")


class SupplyOrderGetSupplyOrderSupplyOrderDetailDeliveryInfoDeliveryProductInfo(
    BaseResponse
):
    """发货物流信息条目.

    Attributes:
        waybill_id: 快递单号。
        delivery_id: 快递公司编码。
        product_infos: 包裹中商品信息。
        delivery_name: 快递公司名称。
        delivery_time: 发货时间，秒级时间戳。
        deliver_type: 配送方式，具体枚举值请参考下文。
        delivery_address: 收货地址。
    """

    waybill_id: Optional[str] = Field(None, description="快递单号")
    delivery_id: Optional[str] = Field(None, description="快递公司编码")
    product_infos: Optional[
        list[
            SupplyOrderGetSupplyOrderSupplyOrderDetailDeliveryInfoDeliveryProductInfoProductInfos
        ]
    ] = Field(None, description="包裹中商品信息")
    delivery_name: Optional[str] = Field(None, description="快递公司名称")
    delivery_time: Optional[int] = Field(None, description="发货时间，秒级时间戳")
    deliver_type: Optional[int] = Field(
        None, description="配送方式，具体枚举值请参考下文"
    )
    delivery_address: Optional[
        SupplyOrderGetSupplyOrderSupplyOrderDetailDeliveryInfoDeliveryProductInfoDeliveryAddress
    ] = Field(None, description="收货地址")


class SupplyOrderGetSupplyOrderSupplyOrderDetailDeliveryInfo(BaseResponse):
    """发货信息.

    Attributes:
        address_info: 地址信息。
        delivery_product_info: 发货物流信息。
        ship_done_time: 发货完成时间，秒级时间戳。
        deliver_method: 订单发货方式，0：普通快递物流，由货品的同名字段决定。
        address_under_review: 审核中的地址。
        address_apply_time: 地址变更申请时间。
        recharge_info: 充值信息。
        e_waybill_order_code: 电子面单号。协议字段为 ewaybill_order_code。
        quality_inspect_type: 质检类型。
        quality_inspect_info: 质检信息。
        dropship_flag: 是否代发货。
    """

    address_info: Optional[
        SupplyOrderGetSupplyOrderSupplyOrderDetailDeliveryInfoAddressInfo
    ] = Field(None, description="地址信息")
    delivery_product_info: Optional[
        list[SupplyOrderGetSupplyOrderSupplyOrderDetailDeliveryInfoDeliveryProductInfo]
    ] = Field(None, description="发货物流信息")
    ship_done_time: Optional[int] = Field(None, description="发货完成时间，秒级时间戳")
    deliver_method: Optional[JSONNumber] = Field(
        None, description="订单发货方式，0：普通快递物流，由货品的同名字段决定"
    )
    address_under_review: Optional[dict[str, JSONValue]] = Field(
        None, description="审核中的地址"
    )
    address_apply_time: Optional[int] = Field(None, description="地址变更申请时间")
    recharge_info: Optional[dict[str, JSONValue]] = Field(None, description="充值信息")
    e_waybill_order_code: Optional[str] = Field(
        None, alias="ewaybill_order_code", description="电子面单号"
    )
    quality_inspect_type: Optional[int] = Field(None, description="质检类型")
    quality_inspect_info: Optional[dict[str, JSONValue]] = Field(
        None, description="质检信息"
    )
    dropship_flag: Optional[int] = Field(None, description="是否代发货")


class SupplyOrderGetSupplyOrderSupplyOrderDetailExtInfo(BaseResponse):
    """扩展信息.

    Attributes:
        customer_notes: 用户备注。
        merchant_notes: 合作商家备注。
        present_notes: 礼物备注。
        confirm_receipt_time: 确认收货时间。
        finder_id: 视频号标识。
        live_id: 直播标识。
        order_scene: 下单场景。
        vip_order_session_id: 会员订单会话标识。
        commission_handling_progress: 佣金处理进度。
    """

    customer_notes: Optional[str] = Field(None, description="用户备注")
    merchant_notes: Optional[str] = Field(None, description="合作商家备注")
    present_notes: Optional[str] = Field(None, description="礼物备注")
    confirm_receipt_time: Optional[int] = Field(None, description="确认收货时间")
    finder_id: Optional[str] = Field(None, description="视频号标识")
    live_id: Optional[str] = Field(None, description="直播标识")
    order_scene: Optional[int] = Field(None, description="下单场景")
    vip_order_session_id: Optional[str] = Field(None, description="会员订单会话标识")
    commission_handling_progress: Optional[int] = Field(
        None, description="佣金处理进度"
    )


class SupplyOrderGetSupplyOrderSupplyOrderDetailAfterSaleOrders(BaseResponse):
    """售后单信息条目.

    Attributes:
        after_sale_order_id: 售后单号。协议字段为 aftersale_order_id。
    """

    after_sale_order_id: Optional[str] = Field(
        None, alias="aftersale_order_id", description="售后单号"
    )


class SupplyOrderGetSupplyOrderSupplyOrderDetailGreetingCardInfo(BaseResponse):
    """贺卡信息.

    Attributes:
        giver_name: 赠送人名称。
        receiver_name: 收件人姓名。
        greeting_message: 祝福语。
    """

    giver_name: Optional[str] = Field(None, description="赠送人名称")
    receiver_name: Optional[str] = Field(None, description="收件人姓名")
    greeting_message: Optional[str] = Field(None, description="祝福语")


class SupplyOrderGetSupplyOrderSupplyOrderDetailCustomInfo(BaseResponse):
    """自定义信息.

    Attributes:
        custom_img_url: 自定义图片链接。
        custom_word: 自定义文字。
        custom_type: 自定义类型。
        custom_preview_img_url: 自定义预览图链接。
    """

    custom_img_url: Optional[str] = Field(None, description="自定义图片链接")
    custom_word: Optional[str] = Field(None, description="自定义文字")
    custom_type: Optional[int] = Field(None, description="自定义类型")
    custom_preview_img_url: Optional[str] = Field(None, description="自定义预览图链接")


class SupplyOrderGetSupplyOrderSupplyOrderDetail(BaseResponse):
    """供货单详情.

    Attributes:
        product_infos: 货品信息。
        price_info: 价格信息。
        delivery_info: 发货信息。
        ext_info: 扩展信息。
        freight: 运费。
        after_sale_orders: 售后单信息。
        greeting_card_info: 贺卡信息。
        custom_info: 自定义信息。
    """

    product_infos: Optional[
        list[SupplyOrderGetSupplyOrderSupplyOrderDetailProductInfos]
    ] = Field(None, description="货品信息")
    price_info: Optional[list[SupplyOrderGetSupplyOrderSupplyOrderDetailPriceInfo]] = (
        Field(None, description="价格信息")
    )
    delivery_info: Optional[SupplyOrderGetSupplyOrderSupplyOrderDetailDeliveryInfo] = (
        Field(None, description="发货信息")
    )
    ext_info: Optional[SupplyOrderGetSupplyOrderSupplyOrderDetailExtInfo] = Field(
        None, description="扩展信息"
    )
    freight: Optional[JSONNumber] = Field(None, description="运费")
    after_sale_orders: Optional[
        list[SupplyOrderGetSupplyOrderSupplyOrderDetailAfterSaleOrders]
    ] = Field(None, description="售后单信息")
    greeting_card_info: Optional[
        SupplyOrderGetSupplyOrderSupplyOrderDetailGreetingCardInfo
    ] = Field(None, description="贺卡信息")
    custom_info: Optional[SupplyOrderGetSupplyOrderSupplyOrderDetailCustomInfo] = Field(
        None, description="自定义信息"
    )


class SupplyOrderGetSupplyOrder(BaseResponse):
    """供货单结构的字段.

    Attributes:
        supply_order_id: 供货单号。
        create_time: 秒级时间戳。
        update_time: 秒级时间戳。
        status: 供货单状态，具体枚举值请参考下文。
        shop_app_id: 合作商家appid。协议字段为 shop_appid。
        shop_name: 合作商家名称。
        order_id: 合作商家订单号。
        supply_order_detail: 供货单详情。
        supplier_app_id: 供货商 AppID。协议字段为 supplier_appid。
        supplier_name: 供货商名称。
    """

    supply_order_id: Optional[str] = Field(None, description="供货单号")
    create_time: Optional[int] = Field(None, description="秒级时间戳")
    update_time: Optional[int] = Field(None, description="秒级时间戳")
    status: Optional[int] = Field(None, description="供货单状态，具体枚举值请参考下文")
    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="合作商家appid"
    )
    shop_name: Optional[str] = Field(None, description="合作商家名称")
    order_id: Optional[str] = Field(None, description="合作商家订单号")
    supply_order_detail: Optional[SupplyOrderGetSupplyOrderSupplyOrderDetail] = Field(
        None, description="供货单详情"
    )
    supplier_app_id: Optional[str] = Field(
        None, alias="supplier_appid", description="供货商 AppID"
    )
    supplier_name: Optional[str] = Field(None, description="供货商名称")


class SupplyOrderGetResponse(BaseResponse):
    """查询供货单详情的响应数据.

    Attributes:
        supply_order: 供货单结构。
    """

    supply_order: Optional[SupplyOrderGetSupplyOrder] = Field(
        None, description="供货单结构"
    )


class SupplyOrderSearchResponse(BaseResponse):
    """搜索供货单的响应数据.

    Attributes:
        supply_order_id_list: 供货单号列表。
        next_page: 分页参数，下一页请求返回。
        total: 总数。
        has_more: 是否还有下一页, true:有下一页。
    """

    supply_order_id_list: Optional[list[str]] = Field(None, description="供货单号列表")
    next_page: Optional[SupplyOrderListNextPage] = Field(
        None, description="分页参数，下一页请求返回"
    )
    total: Optional[int] = Field(None, description="总数")
    has_more: Optional[bool] = Field(None, description="是否还有下一页, true:有下一页")


class SupplyOrderListRequest(BaseRequest):
    """获取供货单列表的请求参数.

    Attributes:
        create_time_range: 供货单创建时间范围。
        status: 供货单状态，具体枚举值请参考下文。
        shop_app_id: 商家appid。协议字段为 shop_appid。
        page_info: 分页参数，上一页请求返回。
        order_id: 订单号，非必填，可通过订单号反查供货单。
        update_time_range: 供货单更新时间范围。
    """

    create_time_range: Optional[RequestObject[CreateTimeRangeFields]] = Field(
        None, description="供货单创建时间范围。"
    )
    status: Optional[int] = Field(
        None, description="供货单状态，具体枚举值请参考下文。"
    )
    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="商家appid。"
    )
    page_info: Optional[RequestObject[PageInfoFields]] = Field(
        None, description="分页参数，上一页请求返回。"
    )
    order_id: Optional[str] = Field(
        None, description="订单号，非必填，可通过订单号反查供货单。"
    )
    update_time_range: Optional[RequestObject[UpdateTimeRangeFields]] = Field(
        None, description="供货单更新时间范围。"
    )


class SupplyOrderGetRequest(BaseRequest):
    """查询供货单详情的请求参数.

    Attributes:
        supply_order_id: 供货单号。
    """

    supply_order_id: str = Field(description="供货单号。")


class SupplyOrderSearchRequest(BaseRequest):
    """搜索供货单的请求参数.

    Attributes:
        search_condition: 搜索条件。
        page_info: 分页参数，上一页请求返回。
    """

    search_condition: RequestObject[SearchConditionFields] = Field(
        description="搜索条件。"
    )
    page_info: Optional[RequestObject[PageInfoFields]] = Field(
        None, description="分页参数，上一页请求返回。"
    )
