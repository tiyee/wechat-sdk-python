"""微信小店商品的数据模型."""

from typing import List, Optional, Union

from pydantic import Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONObject,
    JSONValue,
    RequestFields,
    RequestObject,
)
from .....core.models import StatusResponse as StatusResponse
from .....core.models.account import ProductQualification
from ..._shared import ProductSkuFields
from ._shared import (
    GetGiftProductProductAttrs,
)


class DescInfoFields(RequestFields, total=False):
    """商品详情.

    Attributes:
        imgs: 图片列表。
        desc: 说明。
    """

    imgs: Optional[list[JSONValue]]
    desc: Optional[str]


class CatsFields(RequestFields, total=False):
    """商品类目.

    Attributes:
        cat_id: 类目 ID。
    """

    cat_id: Optional[Union[int, str]]


class CatsV2Fields(RequestFields, total=False):
    """商品类目条目.

    Attributes:
        cat_id: 类目 ID。
    """

    cat_id: Optional[Union[int, str]]


class ValueDetailListFields(RequestFields, total=False):
    """属性值明细.

    Attributes:
        attr_value_id: 属性值 ID。
        attr_value_name: 属性值名称。
        percent: 百分比。
    """

    attr_value_id: Optional[JSONNumber]
    attr_value_name: Optional[str]
    percent: Optional[str]


class AttrsFields(RequestFields, total=False):
    """商品属性集合.

    Attributes:
        attr_key: 属性键。
        attr_value: 属性值。
        attr_id: 属性 ID。
        attr_value_id_list: 属性值 ID 列表。
        value_detail_list: 值详情列表。
        input_form: 输入表单。
    """

    attr_key: Optional[str]
    attr_value: Optional[str]
    attr_id: Optional[JSONNumber]
    attr_value_id_list: Optional[list[JSONNumber]]
    value_detail_list: Optional[list[ValueDetailListFields]]
    input_form: Optional[JSONNumber]


class ExpressInfoFields(RequestFields, total=False):
    """运费信息.

    Attributes:
        template_id: 模板 ID。
        weight: 重量。
        express_type: 是否开启“偏远地区中转集运”。
    """

    template_id: Optional[str]
    weight: Optional[JSONNumber]
    express_type: Optional[JSONNumber]


class LimitedInfoFields(RequestFields, total=False):
    """限购信息.

    Attributes:
        period_type: 周期类型。
        limited_buy_num: 限购数量。
    """

    period_type: Optional[JSONNumber]
    limited_buy_num: Optional[JSONNumber]


class ExtraServiceFields(RequestFields, total=False):
    """额外服务的字段.

    Attributes:
        seven_day_return: 七天无理由退货设置。
        freight_insurance: 运费险。
        damage_guarantee: 破损保障。
        fake_one_pay_three: 假一赔三保障。
        exchange_support: 是否支持换货。
        onsite_installation: 上门安装服务。
    """

    seven_day_return: Optional[JSONNumber]
    freight_insurance: Optional[JSONNumber]
    damage_guarantee: Optional[JSONNumber]
    fake_one_pay_three: Optional[JSONNumber]
    exchange_support: Optional[JSONNumber]
    onsite_installation: Optional[JSONNumber]


class AfterSaleInfoFields(RequestFields, total=False):
    """售后/退货地址的字段.

    Attributes:
        after_sale_address_id: 售后地址 ID。
    """

    after_sale_address_id: Optional[JSONNumber]


class ValueListFields(RequestFields, total=False):
    """属性可选值.

    Attributes:
        key: 字段键名。
        value: 字段值。
        left: 左侧位置。
        right: 右侧位置。
    """

    key: Optional[str]
    value: Optional[str]
    left: Optional[str]
    right: Optional[str]


class SpecificationListFields(RequestFields, total=False):
    """商品规格明细.

    Attributes:
        name: 名称。
        unit: 计量单位。
        is_range: 是否按范围设置。
        value_list: 值列表。
    """

    name: Optional[str]
    unit: Optional[str]
    is_range: Optional[bool]
    value_list: Optional[list[ValueListFields]]


class SizeChartFields(RequestFields, total=False):
    """尺码表的字段.

    Attributes:
        enable: 是否启用。
        specification_list: 规格列表。
    """

    enable: Optional[bool]
    specification_list: Optional[list[SpecificationListFields]]


class TimingOnSaleInfoFields(RequestFields, total=False):
    """商品待开售信息.

    Attributes:
        status: 状态。
        is_hide_price: 是否隐藏价格。
    """

    status: Optional[JSONNumber]
    is_hide_price: Optional[JSONNumber]


class HeadVideosFields(RequestFields, total=False):
    """商品头图视频的字段.

    Attributes:
        video_url: 视频地址。
    """

    video_url: Optional[str]


class SpuDeliverInfoFields(RequestFields, total=False):
    """spu 维度配置全部 sku 预售规则.

    Attributes:
        sku_deliver_info: SKU 发货信息。
        is_spu_range: 是否限定 SPU 范围。
    """

    sku_deliver_info: Optional[JSONObject]
    is_spu_range: Optional[JSONNumber]


class SupplySourceFields(RequestFields, total=False):
    """供货货品的字段.

    Attributes:
        supply_source: 供货来源， 0=小店自营商品，2=第三方商品。
        third_party_source_id: 第三方来源 ID。
    """

    supply_source: Optional[JSONNumber]
    third_party_source_id: Optional[JSONNumber]


class ChannelInfoFields(RequestFields, total=False):
    """商品渠道角色信息.

    Attributes:
        channel_role: 渠道角色。
        master_product_id: 主商品 ID。
    """

    channel_role: Optional[JSONNumber]
    master_product_id: Optional[str]


class FaceActivationFields(RequestFields, total=False):
    """当面激活服务设置.

    Attributes:
        is_open: 是否开启。
        collect_standard_id: 采集标准 ID。
    """

    is_open: Optional[JSONNumber]
    collect_standard_id: Optional[JSONNumber]


class UpdateProductCatsV2Fields(RequestFields, total=False):
    """商品类目条目.

    Attributes:
        cat_id: 类目 ID。
    """

    cat_id: Optional[str]


class UpdateProductAuditFreeExpressInfoFields(RequestFields, total=False):
    """运费信息.

    Attributes:
        template_id: 模板 ID。
        weight: 重量。
        express_type: 是否开启“偏远地区中转集运”。
    """

    template_id: Optional[JSONNumber]
    weight: Optional[JSONNumber]
    express_type: Optional[JSONNumber]


class AuditStrategyFields(RequestFields, total=False):
    """上架策略的字段.

    Attributes:
        hide_err_field_flag: 隐藏商品信息上架， 0=不修改， 1=打开， 2=关闭。
        hit_duplicated_flag: 可上架相似品， 0=不修改， 1=打开， 2=关闭。
        hit_low_risk_rule_flag: 命中低风险规则可上架， 0=不修改， 1=打开， 2=关闭。
    """

    hide_err_field_flag: Optional[JSONNumber]
    hit_duplicated_flag: Optional[JSONNumber]
    hit_low_risk_rule_flag: Optional[JSONNumber]


class ExternalAttributesFields(RequestFields, total=False):
    """属性条目.

    Attributes:
        key: 字段键名。
        value: 字段值。
    """

    key: Optional[str]
    value: Optional[str]


class SupplierFields(RequestFields, total=False):
    """货主的字段.

    Attributes:
        supplier_name: 供货商名称。
        source_platform_type: 来源平台类型。
        source_platform_name: 来源平台名称。
    """

    supplier_name: Optional[str]
    source_platform_type: Optional[JSONNumber]
    source_platform_name: Optional[str]


class SupplierShopPerformanceFields(RequestFields, total=False):
    """货主店铺经营表现的字段.

    Attributes:
        accept_rate_24h: 24 小时内接单率。
        accept_rate_48h: 48 小时内接单率。
        ship_count_30d: 近 30 天发货量。
        ship_count_7d: 近 7 天发货量。
        distribute_product_count: 分销商品数量。
        on_time_ship_rate: 按时发货率。
        merchant_identity: 商户身份。
    """

    accept_rate_24h: Optional[JSONNumber]
    accept_rate_48h: Optional[JSONNumber]
    ship_count_30d: Optional[JSONNumber]
    ship_count_7d: Optional[JSONNumber]
    distribute_product_count: Optional[JSONNumber]
    on_time_ship_rate: Optional[JSONNumber]
    merchant_identity: Optional[str]


class AttrListFields(RequestFields, total=False):
    """商品属性条目.

    Attributes:
        attr_type: 属性类型。
        attr_name: 属性名称。
        attr_value: 属性值。
    """

    attr_type: Optional[JSONNumber]
    attr_name: Optional[str]
    attr_value: Optional[str]


class SkuListFields(RequestFields, total=False):
    """商品规格条目.

    Attributes:
        sku_id: SKU 标识。
        spec_name: 规格名称。
        spec_value: 规格值。
        sku_img: SKU 图片。
        price: 价格。
        stock: 库存。
        stock_type: 库存类型。
    """

    sku_id: Optional[str]
    spec_name: Optional[str]
    spec_value: Optional[str]
    sku_img: Optional[str]
    price: Optional[JSONNumber]
    stock: Optional[JSONNumber]
    stock_type: Optional[JSONNumber]


class LogisticsInfoFields(RequestFields, total=False):
    """商品物流配置.

    Attributes:
        freight_info: 运费信息。
        logistics_template: 物流模板。
    """

    freight_info: Optional[str]
    logistics_template: Optional[str]


class ProductSourceInfoFields(RequestFields, total=False):
    """商品在货源平台信息.

    Attributes:
        visit_url: 访问地址。
        product_id: 商品 ID。
        title: 标题。
        head_img_urls: 主图地址列表。
        detail_img_urls: 详情图片地址列表。
        qualification_list: 资质列表。
        brand: 品牌。
        attr_list: 属性列表。
        sku_list: SKU 列表。
        detail_description: 详细说明。
        logistics_info: 物流信息。
        service_guarantee: 服务保障。
        delivery_time: 配送时间。
    """

    visit_url: Optional[str]
    product_id: Optional[str]
    title: Optional[str]
    head_img_urls: Optional[list[str]]
    detail_img_urls: Optional[list[str]]
    qualification_list: Optional[list[str]]
    brand: Optional[str]
    attr_list: Optional[list[AttrListFields]]
    sku_list: Optional[list[SkuListFields]]
    detail_description: Optional[str]
    logistics_info: Optional[LogisticsInfoFields]
    service_guarantee: Optional[str]
    delivery_time: Optional[str]


class AddProductData(BaseResponse):
    """接口返回的业务数据.

    Attributes:
        product_id: 商品 ID。
        create_time: 创建时间，格式为 YYYY-MM-DD hh:mm:ss。
    """

    product_id: Optional[Union[int, str]] = Field(None, description="商品 ID")
    create_time: Optional[str] = Field(
        None, description="创建时间，格式为 YYYY-MM-DD hh:mm:ss"
    )


class AddProductResponse(BaseResponse):
    """添加商品的响应数据.

    Attributes:
        data: 接口返回的业务数据。
    """

    data: Optional[AddProductData] = Field(None, description="接口返回的业务数据")


class GetProductProductDescInfo(BaseResponse):
    """商品详情.

    Attributes:
        imgs: 商品详情图片(最多20张)。
        desc: 商品详情文字。
    """

    imgs: Optional[list[str]] = Field(
        None, max_length=20, description="商品详情图片(最多20张)"
    )
    desc: Optional[str] = Field(None, description="商品详情文字")


class GetProductProductExpressInfo(BaseResponse):
    """运费信息.

    Attributes:
        template_id: 运费模板ID。
        weight: 商品重量，单位克。
        express_type: 是否开启“偏远地区中转集运”。
    """

    template_id: Optional[str] = Field(None, description="运费模板ID")
    weight: Optional[JSONNumber] = Field(None, description="商品重量，单位克")
    express_type: Optional[int] = Field(None, description="是否开启“偏远地区中转集运”")


class GetProductProductLimitedInfo(BaseResponse):
    """限购信息.

    Attributes:
        period_type: 限购周期类型，0无限购，1按自然日限购，2按自然周限购，3按自然月限购。
        limited_buy_num: 限购数量。
    """

    period_type: Optional[int] = Field(
        None,
        description="限购周期类型，0无限购，1按自然日限购，2按自然周限购，3按自然月限购",
    )
    limited_buy_num: Optional[int] = Field(None, description="限购数量")


class GetProductProductExtraService(BaseResponse):
    """额外服务的字段.

    Attributes:
        seven_day_return: 是否支持七天无理由退货，0-不支持七天无理由，1-支持七天无理由，2-支持七天无理由(定制商品除外)，3-支持七天无理由(使用后不支持)。
        pay_after_use: 先用后付，0-不支持先用后付，1-支持先用后付。
        freight_insurance: 是否支持运费险，0-不支持运费险，1-支持运费险。
        damage_guarantee: 是否支持坏损包退，0-不支持坏损包退，1-支持坏损包退。
        fake_one_pay_three: 是否支持假一赔三，0-不支持假一赔三，1-支持假一赔三。
        exchange_support: 是否支持换货。
        onsite_installation: 是否支持上门安装，0-不支持，1-商家上门安装。
    """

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
        None, description="是否支持坏损包退，0-不支持坏损包退，1-支持坏损包退"
    )
    fake_one_pay_three: Optional[JSONNumber] = Field(
        None, description="是否支持假一赔三，0-不支持假一赔三，1-支持假一赔三"
    )
    exchange_support: Optional[JSONNumber] = Field(None, description="是否支持换货")
    onsite_installation: Optional[JSONNumber] = Field(
        None, description="是否支持上门安装，0-不支持，1-商家上门安装"
    )


class GetProductProductCats(BaseResponse):
    """商品类目条目.

    Attributes:
        cat_id: 商家需要先申请可使用类目。
    """

    cat_id: Optional[Union[int, str]] = Field(
        None, description="商家需要先申请可使用类目"
    )


class GetProductProductCatsV2(BaseResponse):
    """新类目树--商家需要先申请可使用类目条目.

    Attributes:
        cat_id: 新类目树--商家需要先申请可使用类目。
    """

    cat_id: Optional[Union[int, str]] = Field(
        None, description="新类目树--商家需要先申请可使用类目"
    )


class GetProductProductSkusSkuAttrs(BaseResponse):
    """sku属性条目.

    Attributes:
        attr_key: 属性键key（属性自定义用）。
        attr_value: 属性值（属性自定义用）。
    """

    attr_key: Optional[str] = Field(None, description="属性键key（属性自定义用）")
    attr_value: Optional[str] = Field(None, description="属性值（属性自定义用）")


class GetProductProductSkusSkuDeliverInfo(BaseResponse):
    """sku预售信息.

    Attributes:
        stock_type: sku库存情况。
        full_payment_presale_delivery_type: sku发货节点，该字段仅对stock_type=1有效。0:付款后n天发货，1:预售结束后n天发货。
        presale_begin_time: sku预售周期开始时间，秒级时间戳，该字段仅对delivery_type=1有效。
        presale_end_time: sku预售周期结束时间，秒级时间戳，该字段仅对delivery_type=1有效。
        full_payment_presale_delivery_time: sku发货时效。
        spot_after_presale_end: 是否在预售结束后自动转为现货，该字段仅对delivery_type=1有效。0: 否, 1: 是。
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
    spot_after_presale_end: Optional[JSONNumber] = Field(
        None,
        description="是否在预售结束后自动转为现货，该字段仅对delivery_type=1有效。0: 否, 1: 是",
    )


class GetProductProductSkus(BaseResponse):
    """sku信息条目.

    Attributes:
        sku_id: SKU 标识。
        out_sku_id: 外部平台自定义skuID。
        thumb_img: sku小图。
        sale_price: 售卖价格，以分为单位。
        stock_num: sku库存。
        sku_code: 商家自定义的sku编码。
        sku_attrs: sku属性。
        status: sku状态，类似商品状态。
        sku_deliver_info: sku预售信息。
        bar_code: sku条形码。
    """

    sku_id: Optional[Union[int, str]] = Field(None, description="skuID")
    out_sku_id: Optional[str] = Field(None, description="外部平台自定义skuID")
    thumb_img: Optional[str] = Field(None, description="sku小图")
    sale_price: Optional[int] = Field(None, description="售卖价格，以分为单位")
    stock_num: Optional[int] = Field(None, description="sku库存")
    sku_code: Optional[str] = Field(None, description="商家自定义的sku编码")
    sku_attrs: Optional[list[GetProductProductSkusSkuAttrs]] = Field(
        None, description="sku属性"
    )
    status: Optional[int] = Field(None, description="sku状态，类似商品状态")
    sku_deliver_info: Optional[GetProductProductSkusSkuDeliverInfo] = Field(
        None, description="sku预售信息"
    )
    bar_code: Optional[str] = Field(None, description="sku条形码")


class GetProductProductAfterSaleInfo(BaseResponse):
    """商品售后信息.

    Attributes:
        after_sale_address_id: 商品的售后地址id，可使用获取地址详情。
    """

    after_sale_address_id: Optional[str] = Field(
        None, description="商品的售后地址id，可使用获取地址详情"
    )


class GetProductProductProductQuaInfos(BaseResponse):
    """商品资质条目.

    Attributes:
        qua_id: 商品资质id，对应获取类目信息中的字段 product_qua_list[].qua_id。
        qua_url: 商品资质图片列表。
    """

    qua_id: Optional[int] = Field(
        None,
        description="商品资质id，对应获取类目信息中的字段 product_qua_list[].qua_id",
    )
    qua_url: Optional[list[str]] = Field(None, description="商品资质图片列表")


class GetProductProductSizeChartSpecificationListValueList(BaseResponse):
    """尺码值与尺码属性值的映射条目.

    Attributes:
        key: 尺码值。
        value: 尺码属性值。
        left: 尺码属性值的左边界。
        right: 尺码属性值的右边界。
    """

    key: Optional[str] = Field(None, description="尺码值")
    value: Optional[str] = Field(None, description="尺码属性值")
    left: Optional[str] = Field(None, description="尺码属性值的左边界")
    right: Optional[str] = Field(None, description="尺码属性值的右边界")


class GetProductProductSizeChartSpecificationList(BaseResponse):
    """尺码表条目.

    Attributes:
        name: 尺码属性名称。
        unit: 尺码属性值的单位。
        is_range: 尺码属性值是否为区间。
        value_list: 尺码值与尺码属性值的映射列表。
    """

    name: Optional[str] = Field(None, description="尺码属性名称")
    unit: Optional[str] = Field(None, description="尺码属性值的单位")
    is_range: Optional[bool] = Field(None, description="尺码属性值是否为区间")
    value_list: Optional[list[GetProductProductSizeChartSpecificationListValueList]] = (
        Field(None, description="尺码值与尺码属性值的映射列表")
    )


class GetProductProductSizeChart(BaseResponse):
    """尺码信息.

    Attributes:
        enable: 是否启用尺码表。
        specification_list: 尺码表。
    """

    enable: Optional[bool] = Field(None, description="是否启用尺码表")
    specification_list: Optional[list[GetProductProductSizeChartSpecificationList]] = (
        Field(None, description="尺码表")
    )


class GetProductProductTimingOnSaleInfo(BaseResponse):
    """商品待开售信息.

    Attributes:
        status: 状态枚举。
        on_sale_time: 开售时间，秒级时间戳，0为未配置时间。协议字段为 onsale_time。
        is_hide_price: 是否隐藏价格。
        task_id: 待开售任务ID，可用于请求立即开售。
    """

    status: Optional[int] = Field(None, description="状态枚举")
    on_sale_time: Optional[int] = Field(
        None, alias="onsale_time", description="开售时间，秒级时间戳，0为未配置时间"
    )
    is_hide_price: Optional[int] = Field(None, description="是否隐藏价格")
    task_id: Optional[int] = Field(None, description="待开售任务ID，可用于请求立即开售")


class GetProductProductHeadVideos(BaseResponse):
    """商品头图视频的字段.

    Attributes:
        video_url: 视频url。
    """

    video_url: Optional[str] = Field(None, description="视频url")


class GetProductProductSpuDeliverInfo(BaseResponse):
    """spu维度的sku预售配置.

    Attributes:
        sku_deliver_info: sku预售配置。
        is_spu_range: 是否生效。
    """

    sku_deliver_info: Optional[dict[str, JSONValue]] = Field(
        None, description="sku预售配置"
    )
    is_spu_range: Optional[JSONNumber] = Field(None, description="是否生效")


class GetProductProductSupplySource(BaseResponse):
    """供货货品信息.

    Attributes:
        supply_source: 供货来源。
        third_party_source_id: 第三方货源id。
    """

    supply_source: Optional[JSONNumber] = Field(None, description="供货来源")
    third_party_source_id: Optional[int] = Field(None, description="第三方货源id")


class GetProductProductChannelInfo(BaseResponse):
    """商品渠道角色信息.

    Attributes:
        channel_role: 商品渠道角色：0-普通商品，1-主品，2-渠道品。
        master_product_id: 主品商品 id ，仅渠道品（channel_role=2）返回有效值。
    """

    channel_role: Optional[JSONNumber] = Field(
        None, description="商品渠道角色：0-普通商品，1-主品，2-渠道品"
    )
    master_product_id: Optional[str] = Field(
        None, description="主品商品 id ，仅渠道品（channel_role=2）返回有效值"
    )


class GetProductProductFaceActivation(BaseResponse):
    """商品的当面激活设置.

    Attributes:
        is_open: 是否开启当面激活：0-关闭，1-开启。
        collect_standard_id: 当面激活信息采集标准：0-未配置，1-外包装采集SN码、开机后采集SN码，2-外包装采集SN码、开机后采集IMEI码，3-外包装采集SN码、设备/机身SN码（不开机）。
    """

    is_open: Optional[JSONNumber] = Field(
        None, description="是否开启当面激活：0-关闭，1-开启"
    )
    collect_standard_id: Optional[int] = Field(
        None,
        description="当面激活信息采集标准：0-未配置，1-外包装采集SN码、开机后采集SN码，2-外包装采集SN码、开机后采集IMEI码，3-外包装采集SN码、设备/机身SN码（不开机）",
    )


class GetProductProduct(BaseResponse):
    """商品线上数据.

    Attributes:
        product_id: 小店内部商品ID。
        out_product_id: 外部平台自定义商品ID。
        title: 标题。
        sub_title: 副标题。
        head_imgs: 主图,多张,列表,最多9张,每张不超过2MB。
        desc_info: 商品详情。
        deliver_method: 发货方式：0-快递发货；1-无需快递，手机号发货；3-无需快递，可选发货账号类型，默认为0，若为无需快递，则无需填写运费模版id。
        deliver_acct_type: 发货账号：1-微信openid；2-QQ号；3-手机号；4-邮箱。只有deliver_method=3时，本参数有意义。且当发货账号为微信、QQ和邮箱时，需要更新订单接口读取详情字段，详情参考订单接口的说明。
        express_info: 运费信息。
        after_sale_desc: 售后说明。协议字段为 aftersale_desc。
        limited_info: 限购信息。
        extra_service: 额外服务。
        status: 商品线上状态，edit_product和product都会返回该字段。
        edit_status: 商品草稿状态，以edit_product字段返回的值为准，product不返回。
        min_price: 商品 SKU 最小价格（单位：分）。
        cats: 商品类目（旧）。
        cats_v2: 新类目树--商家需要先申请可使用类目。
        attrs: 属性键key（属性自定义用）。
        spu_code: 商家自定义的商品编码。
        brand_id: 品牌id，无品牌为“2100000000”。
        skus: sku信息。
        product_type: 商品类型。1: 小店普通自营商品；2: 福袋抽奖商品；3: 直播间闪电购商品。注意: 福袋抽奖、直播间闪电购类型的商品为只读数据，不支持编辑、上架操作，不支持用data_type=2的参数获取。
        edit_time: 商品草稿最近一次修改时间，指定获取草稿数据的时候才会返回，"data_type"字段控制。
        after_sale_info: 商品售后信息。
        src_product_id: 当商品类型位福袋抽奖商品（即product_type==2）且该抽奖商品由橱窗的自营商品导入生成时有值。
        product_qua_infos: 商品资质列表。
        size_chart: 尺码信息。
        hide_in_window: 是否在店铺首页隐藏。0：不隐藏；1：隐藏。
        timing_on_sale_info: 商品待开售信息。协议字段为 timing_onsale_info。
        short_title: 短标题。
        total_sold_num: 销量。
        release_mode: 发布模式，0: 普通模式；1: 极简模式。
        head_videos: 商品头图视频，如果没有上传则不返回。
        spu_deliver_info: spu维度的sku预售配置。
        supply_source: 供货货品信息。
        sub_status: 商品子状态。
        vertical_head_imgs: 3:4主图，最多1张，尺寸比例要求3:4。
        white_bg_imgs: 纯色底图，最多1张，尺寸比例要求1:1。
        channel_info: 商品渠道角色信息，仅灰度内商家返回该字段。
        face_activation: 当面激活服务信息，仅已开启当面激活的商品返回该字段。
    """

    product_id: Optional[Union[int, str]] = Field(None, description="小店内部商品ID")
    out_product_id: Optional[str] = Field(None, description="外部平台自定义商品ID")
    title: Optional[str] = Field(None, description="标题")
    sub_title: Optional[str] = Field(None, description="副标题")
    head_imgs: Optional[list[str]] = Field(
        None, max_length=9, description="主图,多张,列表,最多9张,每张不超过2MB"
    )
    desc_info: Optional[GetProductProductDescInfo] = Field(None, description="商品详情")
    deliver_method: Optional[JSONNumber] = Field(
        None,
        description="发货方式：0-快递发货；1-无需快递，手机号发货；3-无需快递，可选发货账号类型，默认为0，若为无需快递，则无需填写运费模版id",
    )
    deliver_acct_type: Optional[list[JSONNumber]] = Field(
        None,
        description="发货账号：1-微信openid；2-QQ号；3-手机号；4-邮箱。只有deliver_method=3时，本参数有意义。且当发货账号为微信、QQ和邮箱时，需要更新订单接口读取详情字段，详情参考订单接口的说明",
    )
    express_info: Optional[GetProductProductExpressInfo] = Field(
        None, description="运费信息"
    )
    after_sale_desc: Optional[str] = Field(
        None, alias="aftersale_desc", description="售后说明"
    )
    limited_info: Optional[GetProductProductLimitedInfo] = Field(
        None, description="限购信息"
    )
    extra_service: Optional[GetProductProductExtraService] = Field(
        None, description="额外服务"
    )
    status: Optional[int] = Field(
        None, description="商品线上状态，edit_product和product都会返回该字段"
    )
    edit_status: Optional[int] = Field(
        None, description="商品草稿状态，以edit_product字段返回的值为准，product不返回"
    )
    min_price: Optional[int] = Field(None, description="商品 SKU 最小价格（单位：分）")
    cats: Optional[list[GetProductProductCats]] = Field(
        None, description="商品类目（旧）"
    )
    cats_v2: Optional[list[GetProductProductCatsV2]] = Field(
        None, description="新类目树--商家需要先申请可使用类目"
    )
    attrs: Optional[list[GetGiftProductProductAttrs]] = Field(
        None, description="属性键key（属性自定义用）"
    )
    spu_code: Optional[str] = Field(None, description="商家自定义的商品编码")
    brand_id: Optional[int] = Field(None, description="品牌id，无品牌为“2100000000”")
    skus: Optional[list[GetProductProductSkus]] = Field(None, description="sku信息")
    product_type: Optional[int] = Field(
        None,
        description="商品类型。1: 小店普通自营商品；2: 福袋抽奖商品；3: 直播间闪电购商品。注意: 福袋抽奖、直播间闪电购类型的商品为只读数据，不支持编辑、上架操作，不支持用data_type=2的参数获取",
    )
    edit_time: Optional[int] = Field(
        None,
        description='商品草稿最近一次修改时间，指定获取草稿数据的时候才会返回，"data_type"字段控制',
    )
    after_sale_info: Optional[GetProductProductAfterSaleInfo] = Field(
        None, description="商品售后信息"
    )
    src_product_id: Optional[int] = Field(
        None,
        description="当商品类型位福袋抽奖商品（即product_type==2）且该抽奖商品由橱窗的自营商品导入生成时有值",
    )
    product_qua_infos: Optional[list[GetProductProductProductQuaInfos]] = Field(
        None, description="商品资质列表"
    )
    size_chart: Optional[GetProductProductSizeChart] = Field(
        None, description="尺码信息"
    )
    hide_in_window: Optional[JSONNumber] = Field(
        None, description="是否在店铺首页隐藏。0：不隐藏；1：隐藏"
    )
    timing_on_sale_info: Optional[GetProductProductTimingOnSaleInfo] = Field(
        None, alias="timing_onsale_info", description="商品待开售信息"
    )
    short_title: Optional[str] = Field(None, description="短标题")
    total_sold_num: Optional[int] = Field(None, description="销量")
    release_mode: Optional[JSONNumber] = Field(
        None, description="发布模式，0: 普通模式；1: 极简模式"
    )
    head_videos: Optional[GetProductProductHeadVideos] = Field(
        None, description="商品头图视频，如果没有上传则不返回"
    )
    spu_deliver_info: Optional[GetProductProductSpuDeliverInfo] = Field(
        None, description="spu维度的sku预售配置"
    )
    supply_source: Optional[GetProductProductSupplySource] = Field(
        None, description="供货货品信息"
    )
    sub_status: Optional[int] = Field(None, description="商品子状态")
    vertical_head_imgs: Optional[list[JSONValue]] = Field(
        None, max_length=1, description="3:4主图，最多1张，尺寸比例要求3:4"
    )
    white_bg_imgs: Optional[list[JSONValue]] = Field(
        None, max_length=1, description="纯色底图，最多1张，尺寸比例要求1:1"
    )
    channel_info: Optional[GetProductProductChannelInfo] = Field(
        None, description="商品渠道角色信息，仅灰度内商家返回该字段"
    )
    face_activation: Optional[GetProductProductFaceActivation] = Field(
        None, description="当面激活服务信息，仅已开启当面激活的商品返回该字段"
    )


class GetProductSaleLimitInfo(BaseResponse):
    """商品限售规则.

    Attributes:
        is_limited: 是否受到管控，商品存在售卖限制时，固定返回1。
        title: 售卖限制标题。
        sub_title: 售卖限制描述。
    """

    is_limited: Optional[JSONNumber] = Field(
        None, description="是否受到管控，商品存在售卖限制时，固定返回1"
    )
    title: Optional[str] = Field(None, description="售卖限制标题")
    sub_title: Optional[str] = Field(None, description="售卖限制描述")


class GetProductInfoScoreSubScoreList(BaseResponse):
    """商品信息质量子项条目.

    Attributes:
        audit_remark: 审核备注。
        busi_data_field_api: 商品信息字段名。
        field_name: 字段描述。
    """

    audit_remark: Optional[str] = Field(None, description="审核备注")
    busi_data_field_api: Optional[str] = Field(None, description="商品信息字段名")
    field_name: Optional[str] = Field(None, description="字段描述")


class GetProductInfoScore(BaseResponse):
    """商品信息质量的字段.

    Attributes:
        score_level: 商品信息质量总分等级。
        sub_score_list: 商品信息质量子项。
    """

    score_level: Optional[JSONNumber] = Field(None, description="商品信息质量总分等级")
    sub_score_list: Optional[list[GetProductInfoScoreSubScoreList]] = Field(
        None, description="商品信息质量子项"
    )


class GetProductCmpPriceInfoSkuResultList(BaseResponse):
    """sku高价预警检测结果条目.

    Attributes:
        sku_id: SKU 标识。
        is_expensive_warning: 是否被检测为高价。
    """

    sku_id: Optional[int] = Field(None, description="skuID")
    is_expensive_warning: Optional[bool] = Field(None, description="是否被检测为高价")


class GetProductCmpPriceInfo(BaseResponse):
    """商品高价预警的字段.

    Attributes:
        status: 检测状态。
        sku_result_list: sku高价预警检测结果。
    """

    status: Optional[int] = Field(None, description="检测状态")
    sku_result_list: Optional[list[GetProductCmpPriceInfoSkuResultList]] = Field(
        None, description="sku高价预警检测结果"
    )


class GetProductAuditInfo(BaseResponse):
    """审核信息.

    Attributes:
        user_strategy_flag_list: 提审携带的策略开关列表。
    """

    user_strategy_flag_list: Optional[list[JSONNumber]] = Field(
        None, description="提审携带的策略开关列表"
    )


class GetProductResponse(BaseResponse):
    """获取商品的响应数据.

    Attributes:
        product: 商品线上数据，入参data_type==2时不返回该字段。
        edit_product: 商品草稿数据，入参data_type==1时不返回该字段。
        sale_limit_info: 当日售卖上限提醒，当店铺受到售卖管控时返回，没有返回本字段表示没有无额外限制。
        info_score: 商品信息质量。
        cmp_price_info: 商品高价预警。
        audit_info: 审核信息。
    """

    product: Optional[GetProductProduct] = Field(
        None, description="商品线上数据，入参data_type==2时不返回该字段"
    )
    edit_product: Optional[dict[str, JSONValue]] = Field(
        None, description="商品草稿数据，入参data_type==1时不返回该字段"
    )
    sale_limit_info: Optional[GetProductSaleLimitInfo] = Field(
        None,
        description="当日售卖上限提醒，当店铺受到售卖管控时返回，没有返回本字段表示没有无额外限制",
    )
    info_score: Optional[GetProductInfoScore] = Field(None, description="商品信息质量")
    cmp_price_info: Optional[GetProductCmpPriceInfo] = Field(
        None, description="商品高价预警"
    )
    audit_info: Optional[GetProductAuditInfo] = Field(None, description="审核信息")


class GetProductListResponse(BaseResponse):
    """获取商品列表的响应数据.

    Attributes:
        product_ids: 商品 id 列表。
        next_key: 本次翻页的上下文，用于请求下一页。
        total_num: 商品总数。
    """

    product_ids: Optional[list[str]] = Field(None, description="商品 id 列表")
    next_key: Optional[str] = Field(
        None, description="本次翻页的上下文，用于请求下一页"
    )
    total_num: Optional[int] = Field(None, description="商品总数")


class UpdateProductData(BaseResponse):
    """商品信息.

    Attributes:
        product_id: 小店内部商品 ID。
        update_time: 更新时间，格式为 YYYY-MM-DD hh:mm:ss。
    """

    product_id: Optional[Union[int, str]] = Field(None, description="小店内部商品 ID")
    update_time: Optional[str] = Field(
        None, description="更新时间，格式为 YYYY-MM-DD hh:mm:ss"
    )


class UpdateProductResponse(BaseResponse):
    """更新商品的响应数据.

    Attributes:
        data: 商品信息。
    """

    data: Optional[UpdateProductData] = Field(None, description="商品信息")


class GetProductH5UrlResponse(BaseResponse):
    """获取商品H5短链的响应数据.

    Attributes:
        product_h5_url: 商品 H5 短链。协议字段为 product_h5url。
    """

    product_h5_url: Optional[str] = Field(
        None, alias="product_h5url", description="商品 H5 短链"
    )


class GetProductTagLinkResponse(BaseResponse):
    """获取商品口令的响应数据.

    Attributes:
        product_tag_link: 商品微信口令（只支持微信内打开）。协议字段为 product_taglink。
    """

    product_tag_link: Optional[str] = Field(
        None, alias="product_taglink", description="商品微信口令（只支持微信内打开）"
    )


class GetProductQrCodeResponse(BaseResponse):
    """获取商品二维码的响应数据.

    Attributes:
        product_qr_code: 商品二维码链接。协议字段为 product_qrcode。
    """

    product_qr_code: Optional[str] = Field(
        None, alias="product_qrcode", description="商品二维码链接"
    )


class GetProductSchemeResponse(BaseResponse):
    """获取商品Scheme码的响应数据.

    Attributes:
        open_link: 商品跳转 scheme 码。协议字段为 openlink。
    """

    open_link: Optional[str] = Field(
        None, alias="openlink", description="商品跳转 scheme 码"
    )


class ProductClassifyCategoriesCatsCatInfo(BaseResponse):
    """类目信息.

    Attributes:
        cat_id: 类目 id。
    """

    cat_id: Optional[Union[str, int]] = Field(None, description="类目 id")


class ProductClassifyCategoriesCats(BaseResponse):
    """推荐的多个多级类目信息条目.

    Attributes:
        cat_info: 类目信息。
        has_permission: 是否有该类目的权限。
    """

    cat_info: Optional[ProductClassifyCategoriesCatsCatInfo] = Field(
        None, description="类目信息"
    )
    has_permission: Optional[bool] = Field(None, description="是否有该类目的权限")


class ProductClassifyCategories(BaseResponse):
    """推荐的多个多级类目信息条目.

    Attributes:
        cats: 推荐的多个多级类目信息，每个类目中包含商家是否有权限。
    """

    cats: Optional[
        Union[ProductClassifyCategoriesCats, list[ProductClassifyCategoriesCats]]
    ] = Field(None, description="推荐的多个多级类目信息，每个类目中包含商家是否有权限")


class ProductClassifyResponse(BaseResponse):
    """根据商品信息推荐类目的响应数据.

    Attributes:
        categories: 推荐的多个多级类目信息，每个类目中包含商家是否有权限。
        wrong_cat: 是否类目错放，请求类型为 2 时才返回该字段。
    """

    categories: Optional[list[ProductClassifyCategories]] = Field(
        None, description="推荐的多个多级类目信息，每个类目中包含商家是否有权限"
    )
    wrong_cat: Optional[bool] = Field(
        None, description="是否类目错放，请求类型为 2 时才返回该字段"
    )


class ExternalProductMapPingResponse(BaseResponse):
    """将站外商品属性映射为小店商品属性的响应数据.

    Attributes:
        external_attribute_name: 外部商品属性 key。
        external_attribute_value: 外部商品属性值。
        internal_attribute_name: 内部商品属性 key。
        internal_attribute_value: 内部商品属性值, 可能为多选。
    """

    external_attribute_name: Optional[str] = Field(None, description="外部商品属性 key")
    external_attribute_value: Optional[str] = Field(None, description="外部商品属性值")
    internal_attribute_name: Optional[str] = Field(None, description="内部商品属性 key")
    internal_attribute_value: Optional[list[str]] = Field(
        None, description="内部商品属性值, 可能为多选"
    )


class CategoryPreCheckResponse(BaseResponse):
    """在发布商品前校验类目准入条件的响应数据.

    Attributes:
        all_pass: 检查类目是否可用。
        fail_reasons: 校验不通过的原因（可能为多个）。
    """

    all_pass: Optional[bool] = Field(None, description="检查类目是否可用")
    fail_reasons: Optional[list[JSONValue]] = Field(
        None, description="校验不通过的原因（可能为多个）"
    )


class GetProductAuditStrategyAuditStrategy(BaseResponse):
    """上架策略的字段.

    Attributes:
        hide_err_field_flag: 隐藏商品信息上架， 1=打开， 2=关闭。
        hit_duplicated_flag: 可上架相似品， 1=打开， 2=关闭。
        hit_low_risk_rule_flag: 命中低风险规则可上架， 1=打开， 2=关闭。
    """

    hide_err_field_flag: Optional[JSONNumber] = Field(
        None, description="隐藏商品信息上架， 1=打开， 2=关闭"
    )
    hit_duplicated_flag: Optional[JSONNumber] = Field(
        None, description="可上架相似品， 1=打开， 2=关闭"
    )
    hit_low_risk_rule_flag: Optional[JSONNumber] = Field(
        None, description="命中低风险规则可上架， 1=打开， 2=关闭"
    )


class GetProductAuditStrategyResponse(BaseResponse):
    """获取商品上架策略的响应数据.

    Attributes:
        audit_strategy: 上架策略。
    """

    audit_strategy: Optional[GetProductAuditStrategyAuditStrategy] = Field(
        None, description="上架策略"
    )


class GetProductAuditQuotaAuditQuota(BaseResponse):
    """审核额度的字段.

    Attributes:
        block_status: 是否已被限制，为 1 时提审商品会变为提审 quota 不足状态、需要腾出 quota。0=不限制，1=限制。
        avail_quota: 可用配额，用尽时提审商品会变为提审 quota 不足状态。
        total_quota: 总配额。
        unlimited_type: 是否不限制提审，为 1 时不限制、其他参数可忽略。0=正常判断，1=不受限。
        audit_total_quota: 审核总配额。
        audit_total_remaining: 审核剩余配额。
        new_product_total_quota: 店铺维度, 新增商品时审核总配额。
        new_product_remaining: 店铺维度, 新增商品时审核剩余配额。
        entity_policy_active: 同一主体开设的店铺，新增商品时提审限额是否生效。
        entity_pool_total_quota: 同一主体开设的店铺, 新增商品时提审总额度，与 entity_policy_active 同时返回。
        entity_pool_remaining: 同一主体开设的店铺, 新增商品时提审剩余额度。
    """

    block_status: Optional[int] = Field(
        None,
        description="是否已被限制，为 1 时提审商品会变为提审 quota 不足状态、需要腾出 quota。0=不限制，1=限制",
    )
    avail_quota: Optional[JSONNumber] = Field(
        None, description="可用配额，用尽时提审商品会变为提审 quota 不足状态"
    )
    total_quota: Optional[int] = Field(None, description="总配额")
    unlimited_type: Optional[int] = Field(
        None,
        description="是否不限制提审，为 1 时不限制、其他参数可忽略。0=正常判断，1=不受限",
    )
    audit_total_quota: Optional[int] = Field(None, description="审核总配额")
    audit_total_remaining: Optional[int] = Field(None, description="审核剩余配额")
    new_product_total_quota: Optional[int] = Field(
        None, description="店铺维度, 新增商品时审核总配额"
    )
    new_product_remaining: Optional[JSONNumber] = Field(
        None, description="店铺维度, 新增商品时审核剩余配额"
    )
    entity_policy_active: Optional[JSONNumber] = Field(
        None, description="同一主体开设的店铺，新增商品时提审限额是否生效"
    )
    entity_pool_total_quota: Optional[int] = Field(
        None,
        description="同一主体开设的店铺, 新增商品时提审总额度，与 entity_policy_active 同时返回",
    )
    entity_pool_remaining: Optional[JSONNumber] = Field(
        None, description="同一主体开设的店铺, 新增商品时提审剩余额度"
    )


class GetProductAuditQuotaResponse(BaseResponse):
    """获取商品提审限额的响应数据.

    Attributes:
        audit_quota: 审核额度。
    """

    audit_quota: Optional[GetProductAuditQuotaAuditQuota] = Field(
        None, description="审核额度"
    )


class ExternalProductMapPingNewAttributes(BaseResponse):
    """映射属性结果条目.

    Attributes:
        key: 属性 key。
        value: 属性值。
    """

    key: Optional[str] = Field(None, description="属性 key")
    value: Optional[str] = Field(None, description="属性值")


class ExternalProductMapPingNewResponse(BaseResponse):
    """映射并推荐商品属性的响应数据.

    Attributes:
        attributes: 映射属性结果。
    """

    attributes: Optional[list[ExternalProductMapPingNewAttributes]] = Field(
        None, description="映射属性结果"
    )


class ProductBrandRecommendResponse(BaseResponse):
    """根据商品信息推荐品牌的响应数据.

    Attributes:
        brand_id: 品牌 id。
        brand_name_chinese: 品牌中文名称。
        brand_name_english: 品牌英文名称。
    """

    brand_id: Optional[int] = Field(None, description="品牌 id")
    brand_name_chinese: Optional[str] = Field(None, description="品牌中文名称")
    brand_name_english: Optional[str] = Field(None, description="品牌英文名称")


class AddProductThirdPartySourceResponse(BaseResponse):
    """新增第三方货源信息的响应数据.

    Attributes:
        third_party_source_id: 货源id。
    """

    third_party_source_id: Optional[int] = Field(None, description="货源id")


class GetProductRestrictedInfoDataRestrictedInfoListSceneInfo(BaseResponse):
    """受限场景条目.

    Attributes:
        scene: 受限场景：1=直播间，2=短视频，3=店铺主页及达人橱窗，4=搜索，5=广告，6=订单及卡片，7=优选联盟，8=商品推荐，9=商品售卖，10=隐藏不合规信息。
        source: 策略来源：1=上架策略-低风险，2=上架策略-相似品，3=上架策略-隐藏图片，4=试运营类目，5=橱窗隐藏，6=极简模式，7=售卖限制，8=库存限制（优选联盟观察期）。
    """

    scene: Optional[JSONNumber] = Field(
        None,
        description="受限场景：1=直播间，2=短视频，3=店铺主页及达人橱窗，4=搜索，5=广告，6=订单及卡片，7=优选联盟，8=商品推荐，9=商品售卖，10=隐藏不合规信息",
    )
    source: Optional[JSONNumber] = Field(
        None,
        description="策略来源：1=上架策略-低风险，2=上架策略-相似品，3=上架策略-隐藏图片，4=试运营类目，5=橱窗隐藏，6=极简模式，7=售卖限制，8=库存限制（优选联盟观察期）",
    )


class GetProductRestrictedInfoDataRestrictedInfoList(BaseResponse):
    """商品受限信息条目.

    Attributes:
        product_id: 商品ID。
        scene_info: 受限场景列表（同场景多来源保留全部条目）。
    """

    product_id: Optional[int] = Field(None, description="商品ID")
    scene_info: Optional[
        list[GetProductRestrictedInfoDataRestrictedInfoListSceneInfo]
    ] = Field(None, description="受限场景列表（同场景多来源保留全部条目）")


class GetProductRestrictedInfoData(BaseResponse):
    """接口返回的业务数据.

    Attributes:
        restricted_info_list: 商品受限信息列表，按请求 product_ids 顺序对齐。
    """

    restricted_info_list: Optional[
        list[GetProductRestrictedInfoDataRestrictedInfoList]
    ] = Field(None, description="商品受限信息列表，按请求 product_ids 顺序对齐")


class GetProductRestrictedInfoResponse(BaseResponse):
    """获取商品受限场景信息的响应数据.

    Attributes:
        data: 接口返回的业务数据。
    """

    data: Optional[GetProductRestrictedInfoData] = Field(
        None, description="接口返回的业务数据"
    )


class AddProductRequest(BaseRequest):
    """添加商品的请求参数.

    Attributes:
        out_product_id: 商家自定义商品 ID ，小店后台不作任何唯一性约束，开发者自行保证，一旦添加成功后该字段无法修改，最多 128 字符。
        title: 商品标题须含 1 至 60 个有效字符。每个汉字、字母或数字计一个字符，标题不能仅由数字或英文字母组成。
        sub_title: 副标题，最多 18 字符。
        short_title: 商品短标题，最多 20 字符，用在礼物单等场景的对外展示上，如果没有填写该字段，默认展示商品标题 title 字段的内容。
        head_imgs: 主图，多张，列表，最少 3 张（食品饮料和生鲜类目商品最少 4 张），最多 9 张。
        deliver_method: 发货方式： 0-快递发货，1-无需快递，手机号发货，3-无需快递，可选发货账号类型，默认为 0 ，若为无需快递，则无需填写运费模版 id。
        deliver_acct_type: 发货账号： 1-微信 openid ，2-QQ 号，3-手机号，4-邮箱。
        desc_info: 商品详情。
        cats: 商品类目，大小恒等于 3 （一二三级类目），商品上架后不可修改一级类目。
        cats_v2: 商品类目，新类目树结构，商品上架后不可修改一级类目。
        attrs: 商品参数，部分类目有必填的参数，具体参考获取类目信息中的字段 attr.product_attr_list[].is_required。
        spu_code: 商家编码。
        brand_id: 品牌 id ，无品牌为“2100000000”。
        qualifications: 已废弃，该字段被 product_qua_infos 代替。
        product_qua_infos: 商品资质列表，取代 qualifications 字段。
        express_info: 运费信息。
        after_sale_desc: 售后说明。协议字段为 aftersale_desc。
        limited_info: 限购信息。
        extra_service: 额外服务配置。平台可按商品类目修正不符合规则的服务选项，如关闭该类目不支持的运费险。
        skus: 商品 SKU ，长度最少为 1 ，最大为 500。
        listing: 添加完成后是否立即上架。 1=是，0=否；默认 0。
        after_sale_info: 售后/退货地址。
        size_chart: 尺码表。
        hide_in_window: 是否在店铺首页隐藏。 0=不隐藏，1=隐藏。
        release_mode: 发布模式。 0=普通模式，1=极简模式。
        timing_on_sale_info: 商品待开售信息。协议字段为 timing_onsale_info。
        head_videos: 商品头图视频，最多上传 1 个。
        spu_deliver_info: spu 维度配置全部 sku 预售规则。
        supply_source: 供货货品（商品来源）信息。
        vertical_head_imgs: 3:4主图，最多1张，尺寸比例要求3:4。
        white_bg_imgs: 纯色底图，最多1张，尺寸比例要求1:1。
        channel_info: 商品渠道角色信息，仅灰度内商家传入有效，其他商家传入时该字段被忽略。
        face_activation: 当面激活服务设置。
    """

    out_product_id: Optional[str] = Field(
        None,
        max_length=128,
        description="商家自定义商品 ID ，小店后台不作任何唯一性约束，开发者自行保证，一旦添加成功后该字段无法修改，最多 128 字符。",
    )
    title: str = Field(
        min_length=1,
        max_length=60,
        description="商品标题须含 1 至 60 个有效字符。每个汉字、字母或数字计一个字符，标题不能仅由数字或英文字母组成。",
    )
    sub_title: Optional[str] = Field(
        None, max_length=18, description="副标题，最多 18 字符。"
    )
    short_title: Optional[str] = Field(
        None,
        max_length=20,
        description="商品短标题，最多 20 字符，用在礼物单等场景的对外展示上，如果没有填写该字段，默认展示商品标题 title 字段的内容。",
    )
    head_imgs: List[str] = Field(
        min_length=3,
        max_length=9,
        description="主图，多张，列表，最少 3 张（食品饮料和生鲜类目商品最少 4 张），最多 9 张。",
    )
    deliver_method: Optional[int] = Field(
        0,
        description="发货方式： 0-快递发货，1-无需快递，手机号发货，3-无需快递，可选发货账号类型，默认为 0 ，若为无需快递，则无需填写运费模版 id。",
    )
    deliver_acct_type: Optional[List[int]] = Field(
        None, description="发货账号： 1-微信 openid ，2-QQ 号，3-手机号，4-邮箱。"
    )
    desc_info: Optional[RequestObject[DescInfoFields]] = Field(
        None, description="商品详情。"
    )
    cats: Optional[List[RequestObject[CatsFields]]] = Field(
        None,
        description="商品类目，大小恒等于 3 （一二三级类目），商品上架后不可修改一级类目。",
    )
    cats_v2: Optional[List[RequestObject[CatsV2Fields]]] = Field(
        None, description="商品类目，新类目树结构，商品上架后不可修改一级类目。"
    )
    attrs: Optional[List[RequestObject[AttrsFields]]] = Field(
        None,
        description="商品参数，部分类目有必填的参数，具体参考获取类目信息中的字段 attr.product_attr_list[].is_required。",
    )
    spu_code: Optional[str] = Field(None, description="商家编码。")
    brand_id: Optional[str] = Field(
        None, description="品牌 id ，无品牌为“2100000000”。"
    )
    qualifications: Optional[List[JSONValue]] = Field(
        None, description="已废弃，该字段被 product_qua_infos 代替。"
    )
    product_qua_infos: Optional[List[RequestObject[ProductQualification]]] = Field(
        None, description="商品资质列表，取代 qualifications 字段。"
    )
    express_info: Optional[RequestObject[ExpressInfoFields]] = Field(
        None, description="运费信息。"
    )
    after_sale_desc: Optional[str] = Field(
        None, alias="aftersale_desc", description="售后说明。"
    )
    limited_info: Optional[RequestObject[LimitedInfoFields]] = Field(
        None, description="限购信息。"
    )
    extra_service: Optional[RequestObject[ExtraServiceFields]] = Field(
        None,
        description="额外服务配置。平台可按商品类目修正不符合规则的服务选项，如关闭该类目不支持的运费险。",
    )
    skus: List[RequestObject[ProductSkuFields]] = Field(
        min_length=1,
        max_length=500,
        description="商品 SKU ，长度最少为 1 ，最大为 500。",
    )
    listing: Optional[int] = Field(
        0, description="添加完成后是否立即上架。 1=是，0=否；默认 0。"
    )
    after_sale_info: Optional[RequestObject[AfterSaleInfoFields]] = Field(
        None, description="售后/退货地址。"
    )
    size_chart: Optional[RequestObject[SizeChartFields]] = Field(
        None, description="尺码表。"
    )
    hide_in_window: Optional[int] = Field(
        None, description="是否在店铺首页隐藏。 0=不隐藏，1=隐藏。"
    )
    release_mode: Optional[int] = Field(
        None, description="发布模式。 0=普通模式，1=极简模式。"
    )
    timing_on_sale_info: Optional[RequestObject[TimingOnSaleInfoFields]] = Field(
        None, alias="timing_onsale_info", description="商品待开售信息。"
    )
    head_videos: Optional[RequestObject[HeadVideosFields]] = Field(
        None, description="商品头图视频，最多上传 1 个。"
    )
    spu_deliver_info: Optional[RequestObject[SpuDeliverInfoFields]] = Field(
        None, description="spu 维度配置全部 sku 预售规则。"
    )
    supply_source: Optional[RequestObject[SupplySourceFields]] = Field(
        None, description="供货货品（商品来源）信息。"
    )
    vertical_head_imgs: Optional[List[str]] = Field(
        None, max_length=1, description="3:4主图，最多1张，尺寸比例要求3:4。"
    )
    white_bg_imgs: Optional[List[str]] = Field(
        None, max_length=1, description="纯色底图，最多1张，尺寸比例要求1:1。"
    )
    channel_info: Optional[RequestObject[ChannelInfoFields]] = Field(
        None,
        description="商品渠道角色信息，仅灰度内商家传入有效，其他商家传入时该字段被忽略。",
    )
    face_activation: Optional[RequestObject[FaceActivationFields]] = Field(
        None, description="当面激活服务设置。"
    )


class DeleteProductRequest(BaseRequest):
    """删除商品的请求参数.

    Attributes:
        product_id: 商品 ID （赠品 ID ）。
    """

    product_id: str = Field(description="商品 ID （赠品 ID ）。")


class GetProductRequest(BaseRequest):
    """获取商品的请求参数.

    Attributes:
        product_id: 商品ID。
        data_type: 默认取1 1:获取线上数据 2:获取草稿数据 3:同时获取线上和草稿数据（注意：上架过的商品才有线上数据）。
    """

    product_id: str = Field(description="商品ID。")
    data_type: Optional[int] = Field(
        1,
        description="默认取1 1:获取线上数据 2:获取草稿数据 3:同时获取线上和草稿数据（注意：上架过的商品才有线上数据）。",
    )


class GetProductListRequest(BaseRequest):
    """获取商品列表的请求参数.

    Attributes:
        status: 商品状态，不填默认拉全部商品（不包含从未上架的草稿和回收站商品）。
        page_size: 每页数量（默认 10 ，不超过 30 ）。
        next_key: 由上次请求返回，记录翻页的上下文。
        master_product_id: 主品商品 id。
    """

    status: Optional[int] = Field(
        None,
        description="商品状态，不填默认拉全部商品（不包含从未上架的草稿和回收站商品）。",
    )
    page_size: int = Field(10, le=30, description="每页数量（默认 10 ，不超过 30 ）。")
    next_key: Optional[str] = Field(
        None, description="由上次请求返回，记录翻页的上下文。"
    )
    master_product_id: Optional[str] = Field(None, description="主品商品 id。")


class UpdateProductRequest(BaseRequest):
    """更新商品的请求参数.

    Attributes:
        product_id: 小店内部商品 ID。
        title: 商品标题须含 1 至 60 个有效字符。每个汉字、字母或数字计一个字符，标题不能仅由数字或英文字母组成。
        sub_title: 副标题，最多 18 字符。
        short_title: 商品短标题，最多 20 字符，用在礼物单等场景的对外展示上，如果没有填写该字段，默认展示商品标题 title 字段的内容。
        head_imgs: 主图，多张，列表，最少 3 张（食品饮料和生鲜类目商品最少 4 张），最多 9 张。
        deliver_method: 发货方式： 0-快递发货，1-无需快递，手机号发货，3-无需快递，可选发货账号类型，默认为 0 ，若为无需快递，则无需填写运费模版 id。
        deliver_acct_type: 发货账号： 1-微信 openid ，2-QQ 号，3-手机号，4-邮箱。
        desc_info: 商品详情。
        cats: 商品类目，大小恒等于 3 （一二三级类目），商品上架后不可修改一级类目。
        cats_v2: 商品类目，新类目树结构，商品上架后不可修改一级类目。
        attrs: 商品参数，部分类目有必填的参数，具体参考获取类目信息中的字段 attr.product_attr_list[].is_required。
        spu_code: 商家编码。
        brand_id: 品牌 id ，无品牌为“2100000000”。
        qualifications: 已废弃，该字段被 product_qua_infos 代替。
        product_qua_infos: 商品资质列表，取代 qualifications 字段。
        express_info: 运费信息。
        after_sale_desc: 售后说明。协议字段为 aftersale_desc。
        limited_info: 限购信息。
        extra_service: 额外服务。
        skus: 商品 SKU ，长度最少为 1 ，最大为 500。
        listing: 添加完成后是否立即上架。 1=是，0=否；默认 0。
        after_sale_info: 售后/退货地址。
        size_chart: 尺码表。
        hide_in_window: 是否在店铺首页隐藏。 0=不隐藏，1=隐藏。
        timing_on_sale_info: 商品待开售信息。协议字段为 timing_onsale_info。
        release_mode: 发布模式。 0=普通模式，1=极简模式。
        head_videos: 商品头图视频，最多上传 1 个。
        spu_deliver_info: spu 维度配置全部 sku 预售规则。
        supply_source: 供货货品（商品来源）信息。
        vertical_head_imgs: 3:4主图，最多1张，尺寸比例要求3:4。
        white_bg_imgs: 纯色底图，最多1张，尺寸比例要求1:1。
        channel_info: 商品渠道角色信息，仅灰度内商家传入有效，其他商家传入时该字段被忽略。
        face_activation: 当面激活服务设置。
    """

    product_id: Optional[str] = Field(None, description="小店内部商品 ID。")
    title: str = Field(
        min_length=1,
        max_length=60,
        description="商品标题须含 1 至 60 个有效字符。每个汉字、字母或数字计一个字符，标题不能仅由数字或英文字母组成。",
    )
    sub_title: Optional[str] = Field(
        None, max_length=18, description="副标题，最多 18 字符。"
    )
    short_title: Optional[str] = Field(
        None,
        max_length=20,
        description="商品短标题，最多 20 字符，用在礼物单等场景的对外展示上，如果没有填写该字段，默认展示商品标题 title 字段的内容。",
    )
    head_imgs: List[str] = Field(
        min_length=3,
        max_length=9,
        description="主图，多张，列表，最少 3 张（食品饮料和生鲜类目商品最少 4 张），最多 9 张。",
    )
    deliver_method: Optional[int] = Field(
        0,
        description="发货方式： 0-快递发货，1-无需快递，手机号发货，3-无需快递，可选发货账号类型，默认为 0 ，若为无需快递，则无需填写运费模版 id。",
    )
    deliver_acct_type: Optional[List[int]] = Field(
        None, description="发货账号： 1-微信 openid ，2-QQ 号，3-手机号，4-邮箱。"
    )
    desc_info: Optional[RequestObject[DescInfoFields]] = Field(
        None, description="商品详情。"
    )
    cats: Optional[List[RequestObject[CatsFields]]] = Field(
        None,
        description="商品类目，大小恒等于 3 （一二三级类目），商品上架后不可修改一级类目。",
    )
    cats_v2: Optional[List[RequestObject[UpdateProductCatsV2Fields]]] = Field(
        None, description="商品类目，新类目树结构，商品上架后不可修改一级类目。"
    )
    attrs: Optional[List[RequestObject[AttrsFields]]] = Field(
        None,
        description="商品参数，部分类目有必填的参数，具体参考获取类目信息中的字段 attr.product_attr_list[].is_required。",
    )
    spu_code: Optional[str] = Field(None, description="商家编码。")
    brand_id: Optional[str] = Field(
        None, description="品牌 id ，无品牌为“2100000000”。"
    )
    qualifications: Optional[List[JSONValue]] = Field(
        None, description="已废弃，该字段被 product_qua_infos 代替。"
    )
    product_qua_infos: Optional[List[RequestObject[ProductQualification]]] = Field(
        None, description="商品资质列表，取代 qualifications 字段。"
    )
    express_info: Optional[RequestObject[ExpressInfoFields]] = Field(
        None, description="运费信息。"
    )
    after_sale_desc: Optional[str] = Field(
        None, alias="aftersale_desc", description="售后说明。"
    )
    limited_info: Optional[RequestObject[LimitedInfoFields]] = Field(
        None, description="限购信息。"
    )
    extra_service: Optional[RequestObject[ExtraServiceFields]] = Field(
        None, description="额外服务。"
    )
    skus: List[RequestObject[ProductSkuFields]] = Field(
        min_length=1,
        max_length=500,
        description="商品 SKU ，长度最少为 1 ，最大为 500。",
    )
    listing: Optional[int] = Field(
        0, description="添加完成后是否立即上架。 1=是，0=否；默认 0。"
    )
    after_sale_info: Optional[RequestObject[AfterSaleInfoFields]] = Field(
        None, description="售后/退货地址。"
    )
    size_chart: Optional[RequestObject[SizeChartFields]] = Field(
        None, description="尺码表。"
    )
    hide_in_window: Optional[int] = Field(
        None, description="是否在店铺首页隐藏。 0=不隐藏，1=隐藏。"
    )
    timing_on_sale_info: Optional[RequestObject[TimingOnSaleInfoFields]] = Field(
        None, alias="timing_onsale_info", description="商品待开售信息。"
    )
    release_mode: Optional[int] = Field(
        None, description="发布模式。 0=普通模式，1=极简模式。"
    )
    head_videos: Optional[RequestObject[HeadVideosFields]] = Field(
        None, description="商品头图视频，最多上传 1 个。"
    )
    spu_deliver_info: Optional[RequestObject[SpuDeliverInfoFields]] = Field(
        None, description="spu 维度配置全部 sku 预售规则。"
    )
    supply_source: Optional[RequestObject[SupplySourceFields]] = Field(
        None, description="供货货品（商品来源）信息。"
    )
    vertical_head_imgs: Optional[List[str]] = Field(
        None, max_length=1, description="3:4主图，最多1张，尺寸比例要求3:4。"
    )
    white_bg_imgs: Optional[List[str]] = Field(
        None, max_length=1, description="纯色底图，最多1张，尺寸比例要求1:1。"
    )
    channel_info: Optional[RequestObject[ChannelInfoFields]] = Field(
        None,
        description="商品渠道角色信息，仅灰度内商家传入有效，其他商家传入时该字段被忽略。",
    )
    face_activation: Optional[RequestObject[FaceActivationFields]] = Field(
        None, description="当面激活服务设置。"
    )


class UpdateProductAuditFreeRequest(BaseRequest):
    """免审更新商品的请求参数.

    Attributes:
        product_id: 平台生成的 id。
        spu_code: 商品编码。
        skus: 需要进行更新的 sku。
        limited_info: 限购信息。
        express_info: 运费信息。
        extra_service: 附加服务信息。
        deliver_method: 发货方式，若为无需快递（仅对部分类目开放），则无需填写运费模版 id 。 0=快递发货（默认）， 1=无需快递。
        hide_in_window: 是否在店铺首页隐藏。 0=不隐藏，1=隐藏。
        timing_on_sale_info: 商品待开售信息。协议字段为 timing_onsale_info。
        spu_deliver_info: spu 维度配置全部 sku 预售规则。
        after_sale_info: 售后/退货地址。
        face_activation: 当面激活服务设置。
    """

    product_id: int = Field(description="平台生成的 id。")
    spu_code: Optional[str] = Field(None, description="商品编码。")
    skus: List[RequestObject[ProductSkuFields]] = Field(
        description="需要进行更新的 sku。"
    )
    limited_info: Optional[RequestObject[LimitedInfoFields]] = Field(
        None, description="限购信息。"
    )
    express_info: Optional[RequestObject[UpdateProductAuditFreeExpressInfoFields]] = (
        Field(None, description="运费信息。")
    )
    extra_service: Optional[RequestObject[ExtraServiceFields]] = Field(
        None, description="附加服务信息。"
    )
    deliver_method: Optional[int] = Field(
        0,
        description="发货方式，若为无需快递（仅对部分类目开放），则无需填写运费模版 id 。 0=快递发货（默认）， 1=无需快递。",
    )
    hide_in_window: Optional[int] = Field(
        None, description="是否在店铺首页隐藏。 0=不隐藏，1=隐藏。"
    )
    timing_on_sale_info: Optional[RequestObject[TimingOnSaleInfoFields]] = Field(
        None, alias="timing_onsale_info", description="商品待开售信息。"
    )
    spu_deliver_info: Optional[RequestObject[SpuDeliverInfoFields]] = Field(
        None, description="spu 维度配置全部 sku 预售规则。"
    )
    after_sale_info: Optional[RequestObject[AfterSaleInfoFields]] = Field(
        None, description="售后/退货地址。"
    )
    face_activation: Optional[RequestObject[FaceActivationFields]] = Field(
        None, description="当面激活服务设置。"
    )


class ListingProductRequest(BaseRequest):
    """上架商品的请求参数.

    Attributes:
        product_id: 商品 ID （赠品 ID ）。
    """

    product_id: str = Field(description="商品 ID （赠品 ID ）。")


class DelistingProductRequest(BaseRequest):
    """下架商品的请求参数.

    Attributes:
        product_id: 商品 ID （赠品 ID ）。
    """

    product_id: str = Field(description="商品 ID （赠品 ID ）。")


class CancelAuditProductRequest(BaseRequest):
    """撤回商品审核的请求参数.

    Attributes:
        product_id: 商品 ID （赠品 ID ）。
    """

    product_id: str = Field(description="商品 ID （赠品 ID ）。")


class GetProductH5UrlRequest(BaseRequest):
    """获取商品H5短链的请求参数.

    Attributes:
        product_id: 商品 ID。
        wecom_corp_id: 小店通过关联账号绑定的企业微信 id ，获取方式见获取关联账号企微 id。
        wecom_user_id: 小店通过关联账号绑定的企业微信下的成员 id ，获取方式见获取关联账号企微 id。
    """

    product_id: str = Field(description="商品 ID。")
    wecom_corp_id: Optional[str] = Field(
        None,
        description="小店通过关联账号绑定的企业微信 id ，获取方式见获取关联账号企微 id。",
    )
    wecom_user_id: Optional[str] = Field(
        None,
        description="小店通过关联账号绑定的企业微信下的成员 id ，获取方式见获取关联账号企微 id。",
    )


class GetProductTagLinkRequest(BaseRequest):
    """获取商品口令的请求参数.

    Attributes:
        product_id: 商品 ID。
        wecom_corp_id: 小店通过关联账号绑定的企业微信 id ，获取方式见获取关联账号企微 id。
        wecom_user_id: 小店通过关联账号绑定的企业微信下的成员 id ，获取方式见获取关联账号企微 id。
    """

    product_id: str = Field(description="商品 ID。")
    wecom_corp_id: Optional[str] = Field(
        None,
        description="小店通过关联账号绑定的企业微信 id ，获取方式见获取关联账号企微 id。",
    )
    wecom_user_id: Optional[str] = Field(
        None,
        description="小店通过关联账号绑定的企业微信下的成员 id ，获取方式见获取关联账号企微 id。",
    )


class GetProductQrCodeRequest(BaseRequest):
    """获取商品二维码的请求参数.

    Attributes:
        product_id: 商品 ID。
        qr_code_type: 二维码类型，缺省值为 1。1=二维码，2=标准物料，3=送礼物物料。协议字段为 qrcode_type。
        wecom_corp_id: 小店通过关联账号绑定的企业微信 id ，获取方式见获取关联账号企微 id。
        wecom_user_id: 小店通过关联账号绑定的企业微信下的成员 id ，获取方式见获取关联账号企微 id。
    """

    product_id: str = Field(description="商品 ID。")
    qr_code_type: Optional[int] = Field(
        1,
        alias="qrcode_type",
        description="二维码类型，缺省值为 1。1=二维码，2=标准物料，3=送礼物物料。",
    )
    wecom_corp_id: Optional[str] = Field(
        None,
        description="小店通过关联账号绑定的企业微信 id ，获取方式见获取关联账号企微 id。",
    )
    wecom_user_id: Optional[str] = Field(
        None,
        description="小店通过关联账号绑定的企业微信下的成员 id ，获取方式见获取关联账号企微 id。",
    )


class GetProductSchemeRequest(BaseRequest):
    """获取商品Scheme码的请求参数.

    Attributes:
        product_id: 商品 ID。
        from_app_id: 来源 appid。协议字段为 from_appid。
        expire: 过期时间，单位秒。
        ext_info: 附加信息。
    """

    product_id: str = Field(description="商品 ID。")
    from_app_id: str = Field(alias="from_appid", description="来源 appid。")
    expire: int = Field(description="过期时间，单位秒。")
    ext_info: Optional[str] = Field(None, description="附加信息。")


class ProductClassifyRequest(BaseRequest):
    """根据商品信息推荐类目的请求参数.

    Attributes:
        req_type: 请求类型。1=基于标题和主图推断商品类目，2=基于商品内容判断是否类目错放。
        title: 商品标题。
        head_imgs: 商品主图, 至少传入一个有效的头图 url。
        cat_id: 类目 id, 请求类型为 2 时必填。
    """

    req_type: int = Field(
        description="请求类型。1=基于标题和主图推断商品类目，2=基于商品内容判断是否类目错放。"
    )
    title: Optional[str] = Field(None, description="商品标题。")
    head_imgs: List[str] = Field(
        min_length=1, description="商品主图, 至少传入一个有效的头图 url。"
    )
    cat_id: Optional[str] = Field(None, description="类目 id, 请求类型为 2 时必填。")


class BeginTimingSaleRequest(BaseRequest):
    """使定时开售的商品立即开售的请求参数.

    Attributes:
        product_id: 商品 ID。
        task_id: 定时开售任务 ID, 商品里的字段。
    """

    product_id: int = Field(description="商品 ID。")
    task_id: int = Field(description="定时开售任务 ID, 商品里的字段。")


class CancelTimingSaleRequest(BaseRequest):
    """取消商品开售的请求参数.

    Attributes:
        product_id: 商品 ID。
    """

    product_id: int = Field(description="商品 ID。")


class ExternalProductMapPingRequest(BaseRequest):
    """将站外商品属性映射为小店商品属性的请求参数.

    Attributes:
        cat_id: 叶子类目 id。
        external_attribute_name: 外部商品属性 key。
        external_attribute_value: 外部商品属性值。
        external_category_name: 外部商品类目名称。
    """

    cat_id: int = Field(description="叶子类目 id。")
    external_attribute_name: str = Field(description="外部商品属性 key。")
    external_attribute_value: Optional[str] = Field(
        None, description="外部商品属性值。"
    )
    external_category_name: Optional[str] = Field(
        None, description="外部商品类目名称。"
    )


class CategoryPreCheckRequest(BaseRequest):
    """在发布商品前校验类目准入条件的请求参数.

    Attributes:
        cat_id: 叶子类目 id。
    """

    cat_id: Optional[int] = Field(None, description="叶子类目 id。")


class SetProductAuditStrategyRequest(BaseRequest):
    """设置商品上架策略的请求参数.

    Attributes:
        audit_strategy: 上架策略。
    """

    audit_strategy: RequestObject[AuditStrategyFields] = Field(description="上架策略。")


class GetProductAuditQuotaRequest(BaseRequest):
    """获取商品提审限额的请求参数.

    Attributes:
        cat_id: 商品类目 id，须为叶子类目。
    """

    cat_id: Optional[int] = Field(None, description="商品类目 id，须为叶子类目。")


class ExternalProductMapPingNewRequest(BaseRequest):
    """映射并推荐商品属性的请求参数.

    Attributes:
        cat_id: 叶子类目 id。
        external_category_name: 外部商品类目名称。
        head_imgs: 主图，至少传一张。
        detail_imgs: 详情图。
        title: 商品标题。
        external_attributes: 属性列表。
    """

    cat_id: int = Field(description="叶子类目 id。")
    external_category_name: Optional[str] = Field(
        None, description="外部商品类目名称。"
    )
    head_imgs: List[str] = Field(min_length=1, description="主图，至少传一张。")
    detail_imgs: Optional[List[str]] = Field(None, description="详情图。")
    title: str = Field(description="商品标题。")
    external_attributes: Optional[List[RequestObject[ExternalAttributesFields]]] = (
        Field(None, description="属性列表。")
    )


class ProductBrandRecommendRequest(BaseRequest):
    """根据商品信息推荐品牌的请求参数.

    Attributes:
        cat_id: 叶子类目 id。
        head_imgs: 主图，至少传一张。
        detail_imgs: 详情图。
        title: 商品标题。
    """

    cat_id: int = Field(description="叶子类目 id。")
    head_imgs: List[str] = Field(min_length=1, description="主图，至少传一张。")
    detail_imgs: Optional[List[str]] = Field(None, description="详情图。")
    title: str = Field(description="商品标题。")


class AddProductThirdPartySourceRequest(BaseRequest):
    """新增第三方货源信息的请求参数.

    Attributes:
        scene_value: 场景值。
        publish_method: 商品发布方式，scene_value == 3(其他场景) 时 必填。
        supplier: 货主。
        supplier_shop_performance: 货主店铺经营表现。
        product_source_info: 商品在货源平台的信息。
    """

    scene_value: int = Field(description="场景值。")
    publish_method: Optional[int] = Field(
        None, description="商品发布方式，scene_value == 3(其他场景) 时 必填。"
    )
    supplier: RequestObject[SupplierFields] = Field(description="货主。")
    supplier_shop_performance: Optional[
        RequestObject[SupplierShopPerformanceFields]
    ] = Field(None, description="货主店铺经营表现。")
    product_source_info: RequestObject[ProductSourceInfoFields] = Field(
        description="商品在货源平台的信息。"
    )


class GetProductRestrictedInfoRequest(BaseRequest):
    """获取商品受限场景信息的请求参数.

    Attributes:
        product_ids: 商品 ID 列表。
    """

    product_ids: List[int] = Field(description="商品 ID 列表。")
