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
    offset: Optional[int] = Field(None, description="分页偏移量")
    limit: Optional[int] = Field(None, description="每页返回的记录数")
    next_key: Optional[str] = Field(None, description="下一页查询游标")


class DropShipListResponse(BaseResponse):
    ds_order_id_list: Optional[list[str]] = Field(None, description="代发单号列表")
    next_page: Optional[DropShipListNextPage] = Field(
        None, description="分页参数，下一页请求返回"
    )
    total: Optional[int] = Field(None, description="总数")
    has_more: Optional[bool] = Field(None, description="是否还有下一页, true:有下一页")


class DropShipGetDropShipOrderDropShipOrderDetailProductInfosSkuAttrs(BaseResponse):
    attr_key: Optional[str] = Field(None, description="sku属性/款式类型")
    attr_value: Optional[str] = Field(None, description="属性/款式值")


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
        None, description="预售类型(stock_type=1时返回该字段)，枚举值请参考下文"
    )


class DropShipGetDropShipOrderDropShipOrderDetailProductInfosDropShipInfo(BaseResponse):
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
    real_tel_number: Optional[str] = Field(None, description="脱敏手机号")
    virtual_tel_number: Optional[str] = Field(None, description="完整的虚拟号码")
    get_virtual_tel_cnt: Optional[int] = Field(None, description="主动兑换虚拟号码次数")
    virtual_tel_expire_time: Optional[int] = Field(
        None, description="主动兑换的虚拟号码过期时间"
    )


class DropShipGetDropShipOrderDropShipOrderDetailDeliveryInfoAddressInfo(BaseResponse):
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
    customer_notes: Optional[str] = Field(None, description="用户备注")
    merchant_notes: Optional[str] = Field(None, description="商家备注")
    present_notes: Optional[str] = Field(None, description="礼物备注")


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
    custom_type: Optional[int] = Field(None, description="定制类型，枚举值请参考下文")
    custom_preview_img_url: Optional[str] = Field(
        None, description="定制预览图片，开启了定制预览时返回"
    )


class DropShipGetDropShipOrderDropShipOrderDetail(BaseResponse):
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
    dropship_order: Optional[DropShipGetDropShipOrder] = Field(
        None, description="代发单结构"
    )


class DropShipSearchNextPage(BaseResponse):
    offset: Optional[int] = Field(None, description="分页偏移量")
    limit: Optional[int] = Field(None, description="每页返回的记录数")


class DropShipSearchResponse(BaseResponse):
    ds_order_id_list: Optional[list[str]] = Field(None, description="代发单号列表")
    next_page: Optional[DropShipSearchNextPage] = Field(
        None, description="分页参数，下一页请求返回"
    )
    total: Optional[int] = Field(None, description="总数")
    has_more: Optional[bool] = Field(None, description="是否还有下一页, true:有下一页")


class DropShipListRequest(BaseRequest):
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
    ds_order_id: str = Field(description="代发单号。")


class DropShipSearchRequest(BaseRequest):
    search_condition: RequestObject[SearchConditionFields] = Field(
        description="搜索条件。"
    )
    page_info: Optional[RequestObject[PageInfoFields]] = Field(
        None, description="分页参数，上一页请求返回。"
    )
