"""微信小店一件代发订单的数据模型."""

from typing import Optional

from pydantic import Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from .....core.models import StatusResponse as StatusResponse


class CreateTimeRangeFields(RequestFields, total=False):
    """代发单创建时间范围的字段.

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
    """代发单更新时间范围的字段.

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
        order_id: 订单号，非必填，可根据订单号反查代发单。
        shop_appid: 店铺 AppID。
        status: 代发单状态，100 待发货、199 部分发货、200 已发货、300 已取消。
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


class DropShipListNextPage(BaseResponse):
    """分页参数.

    Attributes:
        offset: 分页偏移量。
        limit: 每页返回的记录数。
        next_key: 下一页查询游标。
    """

    offset: Optional[int] = Field(None, description="分页偏移量")
    limit: Optional[int] = Field(None, description="每页返回的记录数")
    next_key: Optional[str] = Field(None, description="下一页查询游标")


class DropShipListResponse(BaseResponse):
    """获取代发单列表的响应数据.

    Attributes:
        ds_order_id_list: 代发单号列表。
        next_page: 分页参数，下一页请求返回。
        total: 总数。
        has_more: 是否还有下一页, true:有下一页。
    """

    ds_order_id_list: Optional[list[str]] = Field(None, description="代发单号列表")
    next_page: Optional[DropShipListNextPage] = Field(
        None, description="分页参数，下一页请求返回"
    )
    total: Optional[int] = Field(None, description="总数")
    has_more: Optional[bool] = Field(None, description="是否还有下一页, true:有下一页")


class DropShipGetDropShipOrderDropShipOrderDetailProductInfosSkuAttrs(BaseResponse):
    """sku属性/款式信息条目.

    Attributes:
        attr_key: sku属性/款式类型。
        attr_value: 属性/款式值。
    """

    attr_key: Optional[str] = Field(None, description="sku属性/款式类型")
    attr_value: Optional[str] = Field(None, description="属性/款式值")


class DropShipGetDropShipOrderDropShipOrderDetailProductInfosSkuDeliverInfo(
    BaseResponse
):
    """商品发货信息.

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


class DropShipGetDropShipOrderDropShipOrderDetailProductInfosDropShipInfo(BaseResponse):
    """代发相关信息.

    Attributes:
        ds_order_id: 代发单号。
        delivery_status: 发货状态，枚举值请参考下文。
        after_sale_status: 售后状态，0：无售后/售后被关闭；1：商品售后中，详情需联系商家；2：商品已售后完成(退货/退款完成)。协议字段为 aftersale_status。
        cancel_time: 取消时间，秒级时间戳。
        cancel_scene: 取消原因，1：售后，2：商家取消代发。
        preshipment_change_sku_state: 换货申请状态， 3：等待商家处理。
    """

    ds_order_id: Optional[str] = Field(None, description="代发单号")
    delivery_status: Optional[int] = Field(
        None, description="发货状态，枚举值请参考下文"
    )
    after_sale_status: Optional[int] = Field(
        None,
        alias="aftersale_status",
        description="售后状态，0：无售后/售后被关闭；1：商品售后中，详情需联系商家；2：商品已售后完成(退货/退款完成)",
    )
    cancel_time: Optional[int] = Field(None, description="取消时间，秒级时间戳")
    cancel_scene: Optional[JSONNumber] = Field(
        None, description="取消原因，1：售后，2：商家取消代发"
    )
    preshipment_change_sku_state: Optional[JSONNumber] = Field(
        None, description="换货申请状态， 3：等待商家处理"
    )


class DropShipGetDropShipOrderDropShipOrderDetailProductInfos(BaseResponse):
    """商品信息条目.

    Attributes:
        product_id: 商品spuid。
        sku_id: 商品skuid。
        thumb_img: sku小图。
        sku_cnt: sku数量。
        title: 商品标题。
        sku_code: 商品编码。
        sku_attrs: sku属性/款式信息。
        out_product_id: 商品外部spuid。
        out_sku_id: 商品外部skuid。
        out_warehouse_id: 区域库存id。
        sku_deliver_info: 商品发货信息。
        delivery_deadline: 商品发货时效，超时此时间未发货即为发货超时。
        is_free_gift: 是否赠品，非必填，赠品商品返回，1:是赠品。
        product_unique_id: 商品常量编号，订单内商品唯一标识，下单后不会发生变化，可用于判断商品是否更换款式。
        dropship_info: 代发相关信息。
    """

    product_id: Optional[str] = Field(None, description="商品spuid")
    sku_id: Optional[str] = Field(None, description="商品skuid")
    thumb_img: Optional[str] = Field(None, description="sku小图")
    sku_cnt: Optional[int] = Field(None, description="sku数量")
    title: Optional[str] = Field(None, description="商品标题")
    sku_code: Optional[str] = Field(None, description="商品编码")
    sku_attrs: Optional[
        list[DropShipGetDropShipOrderDropShipOrderDetailProductInfosSkuAttrs]
    ] = Field(None, description="sku属性/款式信息")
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


class DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoAddressInfoTelNumberExtInfo(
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


class DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoAddressInfo(BaseResponse):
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
        DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoAddressInfoTelNumberExtInfo
    ] = Field(None, description="额外的联系方式信息（虚拟号码相关")
    use_tel_number: Optional[JSONNumber] = Field(
        None, description="0：不使用虚拟号码，1：使用虚拟号码"
    )
    hash_code: Optional[str] = Field(
        None, description="标识当前店铺下一个唯一的用户收货地址"
    )
    national_code: Optional[str] = Field(None, description="地址对应的行政区划代码")


class DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoDeliveryProductInfoProductInfos(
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


class DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoDeliveryProductInfoDeliveryAddress(
    BaseResponse
):
    """发货地址的字段.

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
        DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoAddressInfoTelNumberExtInfo
    ] = Field(None, description="额外的联系方式信息（虚拟号码相关")
    use_tel_number: Optional[JSONNumber] = Field(
        None, description="0：不使用虚拟号码，1：使用虚拟号码"
    )
    hash_code: Optional[str] = Field(
        None, description="标识当前店铺下一个唯一的用户收货地址"
    )


class DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoDeliveryProductInfo(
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
        delivery_address: 发货地址。
    """

    waybill_id: Optional[str] = Field(None, description="快递单号")
    delivery_id: Optional[str] = Field(None, description="快递公司编码")
    product_infos: Optional[
        list[
            DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoDeliveryProductInfoProductInfos
        ]
    ] = Field(None, description="包裹中商品信息")
    delivery_name: Optional[str] = Field(None, description="快递公司名称")
    delivery_time: Optional[int] = Field(None, description="发货时间，秒级时间戳")
    deliver_type: Optional[int] = Field(
        None, description="配送方式，具体枚举值请参考下文"
    )
    delivery_address: Optional[
        DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoDeliveryProductInfoDeliveryAddress
    ] = Field(None, description="发货地址")


class DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfo(BaseResponse):
    """发货信息.

    Attributes:
        address_info: 地址信息。
        delivery_product_info: 发货物流信息。
        ship_done_time: 发货完成时间，秒级时间戳。
        deliver_method: 订单发货方式，0：普通物流，1/3：虚拟发货，由商品的同名字段决定。
    """

    address_info: Optional[
        DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoAddressInfo
    ] = Field(None, description="地址信息")
    delivery_product_info: Optional[
        list[DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoDeliveryProductInfo]
    ] = Field(None, description="发货物流信息")
    ship_done_time: Optional[int] = Field(None, description="发货完成时间，秒级时间戳")
    deliver_method: Optional[JSONNumber] = Field(
        None,
        description="订单发货方式，0：普通物流，1/3：虚拟发货，由商品的同名字段决定",
    )


class DropShipGetDropShipOrderDropShipOrderDetailExtInfo(BaseResponse):
    """扩展信息.

    Attributes:
        customer_notes: 用户备注。
        merchant_notes: 商家备注。
        present_notes: 礼物备注。
    """

    customer_notes: Optional[str] = Field(None, description="用户备注")
    merchant_notes: Optional[str] = Field(None, description="商家备注")
    present_notes: Optional[str] = Field(None, description="礼物备注")


class DropShipGetDropShipOrderDropShipOrderDetailGreetingCardInfo(BaseResponse):
    """需代写的商品贺卡信息.

    Attributes:
        giver_name: 贺卡落款，用户选填。
        receiver_name: 贺卡称谓，用户选填。
        greeting_message: 贺卡内容，用户必填。
    """

    giver_name: Optional[str] = Field(None, description="贺卡落款，用户选填")
    receiver_name: Optional[str] = Field(None, description="贺卡称谓，用户选填")
    greeting_message: Optional[str] = Field(None, description="贺卡内容，用户必填")


class DropShipGetDropShipOrderDropShipOrderDetailCustomInfo(BaseResponse):
    """商品定制信息.

    Attributes:
        custom_img_url: 定制图片，custom_type=2时返回。
        custom_word: 定制文字，custom_type=1时返回。
        custom_type: 定制类型，枚举值请参考下文。
        custom_preview_img_url: 定制预览图片，开启了定制预览时返回。
    """

    custom_img_url: Optional[str] = Field(
        None, description="定制图片，custom_type=2时返回"
    )
    custom_word: Optional[str] = Field(
        None, description="定制文字，custom_type=1时返回"
    )
    custom_type: Optional[int] = Field(None, description="定制类型，枚举值请参考下文")
    custom_preview_img_url: Optional[str] = Field(
        None, description="定制预览图片，开启了定制预览时返回"
    )


class DropShipGetDropShipOrderDropShipOrderDetail(BaseResponse):
    """代发单详情.

    Attributes:
        product_infos: 商品信息。
        delivery_info: 发货信息。
        ext_info: 扩展信息。
        greeting_card_info: 需代写的商品贺卡信息。
        custom_info: 商品定制信息。
    """

    product_infos: Optional[
        list[DropShipGetDropShipOrderDropShipOrderDetailProductInfos]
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
    """代发单结构的字段.

    Attributes:
        ds_order_id: 代发单号。
        create_time: 秒级时间戳。
        update_time: 秒级时间戳。
        status: 代发单状态，具体枚举值请参考下文。
        shop_app_id: 商家appid。协议字段为 shop_appid。
        shop_name: 商家名称。
        order_id: 关联订单号。
        dropship_order_detail: 代发单详情。
    """

    ds_order_id: Optional[str] = Field(None, description="代发单号")
    create_time: Optional[int] = Field(None, description="秒级时间戳")
    update_time: Optional[int] = Field(None, description="秒级时间戳")
    status: Optional[int] = Field(None, description="代发单状态，具体枚举值请参考下文")
    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="商家appid"
    )
    shop_name: Optional[str] = Field(None, description="商家名称")
    order_id: Optional[str] = Field(None, description="关联订单号")
    dropship_order_detail: Optional[DropShipGetDropShipOrderDropShipOrderDetail] = (
        Field(None, description="代发单详情")
    )


class DropShipGetResponse(BaseResponse):
    """查询代发单详情的响应数据.

    Attributes:
        dropship_order: 代发单结构。
    """

    dropship_order: Optional[DropShipGetDropShipOrder] = Field(
        None, description="代发单结构"
    )


class DropShipSearchNextPage(BaseResponse):
    """分页参数.

    Attributes:
        offset: 分页偏移量。
        limit: 每页返回的记录数。
    """

    offset: Optional[int] = Field(None, description="分页偏移量")
    limit: Optional[int] = Field(None, description="每页返回的记录数")


class DropShipSearchResponse(BaseResponse):
    """搜索代发单的响应数据.

    Attributes:
        ds_order_id_list: 代发单号列表。
        next_page: 分页参数，下一页请求返回。
        total: 总数。
        has_more: 是否还有下一页, true:有下一页。
    """

    ds_order_id_list: Optional[list[str]] = Field(None, description="代发单号列表")
    next_page: Optional[DropShipSearchNextPage] = Field(
        None, description="分页参数，下一页请求返回"
    )
    total: Optional[int] = Field(None, description="总数")
    has_more: Optional[bool] = Field(None, description="是否还有下一页, true:有下一页")


class DropShipListRequest(BaseRequest):
    """获取代发单列表的请求参数.

    Attributes:
        create_time_range: 代发单创建时间范围。
        status: 代发单状态，具体枚举值请参考下文。
        shop_app_id: 商家appid。协议字段为 shop_appid。
        page_info: 分页参数，上一页请求返回。
        order_id: 订单号，非必填，可通过订单号反查代发单。
        update_time_range: 代发单更新时间范围。
    """

    create_time_range: Optional[RequestObject[CreateTimeRangeFields]] = Field(
        None, description="代发单创建时间范围。"
    )
    status: Optional[int] = Field(
        None, description="代发单状态，具体枚举值请参考下文。"
    )
    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="商家appid。"
    )
    page_info: Optional[RequestObject[PageInfoFields]] = Field(
        None, description="分页参数，上一页请求返回。"
    )
    order_id: Optional[str] = Field(
        None, description="订单号，非必填，可通过订单号反查代发单。"
    )
    update_time_range: Optional[RequestObject[UpdateTimeRangeFields]] = Field(
        None, description="代发单更新时间范围。"
    )


class DropShipGetRequest(BaseRequest):
    """查询代发单详情的请求参数.

    Attributes:
        ds_order_id: 代发单号。
    """

    ds_order_id: str = Field(description="代发单号。")


class DropShipSearchRequest(BaseRequest):
    """搜索代发单的请求参数.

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
