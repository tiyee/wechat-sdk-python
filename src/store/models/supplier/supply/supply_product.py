"""微信小店供货商品的数据模型."""

from typing import Annotated, List, Optional, Union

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
    GetCategoryDetailAttrProductRequirement,
    GetCategoryDetailAttrSizeChart,
    SupplyOrderGetSupplyOrderSupplyOrderDetailProductInfosSkuAttrs,
)


class HeadVideosFields(RequestFields, total=False):
    """视频头图条目.

    Attributes:
        video_url: 视频地址。
    """

    video_url: Optional[str]


class CatsFields(RequestFields, total=False):
    """三级类目信息条目.

    Attributes:
        cat_id: 类目 ID。
    """

    cat_id: Optional[JSONNumber]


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
    """货品参数属性条目.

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


class ProductQuaInfosFields(RequestFields, total=False):
    """货品资质信息条目.

    Attributes:
        qua_id: 资质 ID。
        qua_url: 资质证明链接。
    """

    qua_id: Optional[JSONNumber]
    qua_url: Optional[list[JSONValue]]


class PriceInfoFields(RequestFields, total=False):
    """商品价格信息.

    Attributes:
        cost_price: 成本价。
        suggest_retail_price: 建议零售价。
        lowest_retail_price: 最低零售价。
    """

    cost_price: Optional[JSONNumber]
    suggest_retail_price: Optional[JSONNumber]
    lowest_retail_price: Optional[JSONNumber]


class SkuAttrsFields(RequestFields, total=False):
    """SKU 的销售属性.

    Attributes:
        attr_key: 属性键。
        attr_value: 属性值。
        attr_id: 属性 ID。
        attr_value_id_list: 属性值 ID 列表。
        input_form: 输入表单。
    """

    attr_key: Optional[str]
    attr_value: Optional[str]
    attr_id: Optional[JSONNumber]
    attr_value_id_list: Optional[list[JSONNumber]]
    input_form: Optional[JSONNumber]


class SkusFields(RequestFields, total=False):
    """SKU条目.

    Attributes:
        out_sku_id: 外部 SKU 标识。
        thumb_img: 缩略图。
        price_info: 价格信息。
        stock_num: 库存数量。
        sku_code: SKU 编码。
        bar_code: 条形码。
        sku_attrs: SKU 属性。
    """

    out_sku_id: Optional[str]
    thumb_img: Optional[str]
    price_info: Optional[PriceInfoFields]
    stock_num: Optional[JSONNumber]
    sku_code: Optional[str]
    bar_code: Optional[str]
    sku_attrs: Optional[list[SkuAttrsFields]]


class ExpressInfoFields(RequestFields, total=False):
    """运费信息.

    Attributes:
        template_id: 模板 ID。
        weight: 重量。
    """

    template_id: Optional[JSONNumber]
    weight: Optional[JSONNumber]


class ExtraServiceFields(RequestFields, total=False):
    """额外的售后服务的字段.

    Attributes:
        seven_day_return: 七天无理由退货设置。
    """

    seven_day_return: Optional[JSONNumber]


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
    """尺码表信息.

    Attributes:
        enable: 是否启用。
        specification_list: 规格列表。
    """

    enable: Optional[bool]
    specification_list: Optional[list[SpecificationListFields]]


class StockDiffFields(RequestFields, total=False):
    """库存变动信息.

    Attributes:
        diff_type: 差异类型。
        num: 数量。
    """

    diff_type: Optional[JSONNumber]
    num: Optional[JSONNumber]


class UpdateSupplyProductSkusFields(RequestFields, total=False):
    """SKU条目.

    Attributes:
        sku_id: SKU 标识。
        thumb_img: 缩略图。
        price_info: 价格信息。
        stock_num: 库存数量。
        stock_diff: 库存变动量。
        sku_code: SKU 编码。
        bar_code: 条形码。
        sku_attrs: SKU 属性。
    """

    sku_id: Optional[JSONNumber]
    thumb_img: Optional[str]
    price_info: Optional[PriceInfoFields]
    stock_num: Optional[JSONNumber]
    stock_diff: Optional[StockDiffFields]
    sku_code: Optional[str]
    bar_code: Optional[str]
    sku_attrs: Optional[list[SkuAttrsFields]]


class UpdateSupplyProductAuditFreeSkusFields(RequestFields, total=False):
    """免审核更新供货商品的规格.

    Attributes:
        sku_id: SKU 标识。
        sku_code: SKU 编码。
        stock_diff: 库存变动量。
        price_info: 价格信息。
        is_delete: 是否删除。
        status: 状态。
    """

    sku_id: Optional[JSONNumber]
    sku_code: Optional[str]
    stock_diff: Optional[StockDiffFields]
    price_info: Optional[PriceInfoFields]
    is_delete: Optional[JSONNumber]
    status: Optional[JSONNumber]


class ExternalAttributesFields(RequestFields, total=False):
    """属性条目.

    Attributes:
        key: 字段键名。
        value: 字段值。
    """

    key: Optional[str]
    value: Optional[str]


class SupplyProductDescription(RequestFields, total=False):
    """货品详情.

    Attributes:
        imgs: 图片列表，最小长度为 1，最大长度为 20。
    """

    imgs: Optional[Annotated[list[JSONValue], Field(min_length=1, max_length=20)]]


class GetCategoryProductRuleInfo(BaseResponse):
    """类目信息.

    Attributes:
        cat_id: 类目ID。
        name: 类目名称。
    """

    cat_id: Optional[Union[int, str]] = Field(None, description="类目ID")
    name: Optional[str] = Field(None, description="类目名称")


class GetCategoryProductRuleProductAttrListRequiredRuleOrCombinatorsAndCombinatorsTextConditions(
    BaseResponse
):
    """检查参数条目.

    Attributes:
        check_field: 检查的字段。
        oper_type: 操作类型。
        keywords: 关键字列表。
    """

    check_field: Optional[JSONNumber] = Field(None, description="检查的字段")
    oper_type: Optional[int] = Field(None, description="操作类型")
    keywords: Optional[list[JSONValue]] = Field(None, description="关键字列表")


class GetCategoryProductRuleProductAttrListRequiredRuleOrCombinatorsAndCombinators(
    BaseResponse
):
    """必须同时满足的属性规则组合.

    Attributes:
        combine_type: 组合类型。
        text_conditions: 检查参数。
    """

    combine_type: Optional[int] = Field(None, description="组合类型")
    text_conditions: Optional[
        list[
            GetCategoryProductRuleProductAttrListRequiredRuleOrCombinatorsAndCombinatorsTextConditions
        ]
    ] = Field(None, description="检查参数")


class GetCategoryProductRuleProductAttrListRequiredRuleOrCombinators(BaseResponse):
    """满足任意一项即可的属性规则组合.

    Attributes:
        and_combinators: 规则组合, 关系固定为and。
    """

    and_combinators: Optional[
        GetCategoryProductRuleProductAttrListRequiredRuleOrCombinatorsAndCombinators
    ] = Field(None, description="规则组合, 关系固定为and")


class GetCategoryProductRuleProductAttrListRequiredRule(BaseResponse):
    """填写规则.

    Attributes:
        rule_type: 规则类型，1-必填 2-选填 3-条件必填，依赖or_combinators。
        or_combinators: 规则组合, 关系固定为or。
    """

    rule_type: Optional[int] = Field(
        None, description="规则类型，1-必填 2-选填 3-条件必填，依赖or_combinators"
    )
    or_combinators: Optional[
        list[GetCategoryProductRuleProductAttrListRequiredRuleOrCombinators]
    ] = Field(None, description="规则组合, 关系固定为or")


class GetCategoryProductRuleProductAttrList(BaseResponse):
    """产品属性条目.

    Attributes:
        name: 类目必填项名称。
        value: 可选项列表。
        hint: 输入提示，请填写提示语。
        append_allowed: 允许添加选项，当type为select_one/select_many时，标识是否允许添加新选项（value中不存在的选项）。
        type_v2: 属性类型v2，共7种类型。
        required_rule: 填写规则。
        type: 业务类型。
    """

    name: Optional[str] = Field(None, description="类目必填项名称")
    value: Optional[str] = Field(None, description="可选项列表")
    hint: Optional[str] = Field(None, description="输入提示，请填写提示语")
    append_allowed: Optional[bool] = Field(
        None,
        description="允许添加选项，当type为select_one/select_many时，标识是否允许添加新选项（value中不存在的选项）",
    )
    type_v2: Optional[str] = Field(None, description="属性类型v2，共7种类型")
    required_rule: Optional[GetCategoryProductRuleProductAttrListRequiredRule] = Field(
        None, description="填写规则"
    )
    type: Optional[str] = Field(None, description="业务类型")


class GetCategoryProductRuleSaleAttrList(BaseResponse):
    """销售属性条目.

    Attributes:
        name: 类目必填项名称。
        value: 可选项列表。
        hint: 输入提示，请填写提示语。
        append_allowed: 允许添加选项，当type为select_one/select_many时，标识是否允许添加新选项（value中不存在的选项）。
        type_v2: 属性类型v2，共7种类型。
        required_rule: 填写规则。
    """

    name: Optional[str] = Field(None, description="类目必填项名称")
    value: Optional[str] = Field(None, description="可选项列表")
    hint: Optional[str] = Field(None, description="输入提示，请填写提示语")
    append_allowed: Optional[bool] = Field(
        None,
        description="允许添加选项，当type为select_one/select_many时，标识是否允许添加新选项（value中不存在的选项）",
    )
    type_v2: Optional[str] = Field(None, description="属性类型v2，共7种类型")
    required_rule: Optional[dict[str, JSONValue]] = Field(None, description="填写规则")


class GetCategoryProductRuleProductQuaListRequiredRuleOrCombinatorsAndCombinatorsTextConditions(
    BaseResponse
):
    """文本匹配条件条目.

    Attributes:
        check_field: 核验字段。
        oper_type: 操作类型。
        keywords: 关键词。
    """

    check_field: Optional[int] = Field(None, description="核验字段")
    oper_type: Optional[int] = Field(None, description="操作类型")
    keywords: Optional[list[str]] = Field(None, description="关键词")


class GetCategoryProductRuleProductQuaListRequiredRuleOrCombinatorsAndCombinators(
    BaseResponse
):
    """必须同时满足的条件条目.

    Attributes:
        combine_type: 组合类型。
        text_conditions: 文本匹配条件。
    """

    combine_type: Optional[int] = Field(None, description="组合类型")
    text_conditions: Optional[
        list[
            GetCategoryProductRuleProductQuaListRequiredRuleOrCombinatorsAndCombinatorsTextConditions
        ]
    ] = Field(None, description="文本匹配条件")


class GetCategoryProductRuleProductQuaListRequiredRuleOrCombinators(BaseResponse):
    """可择一满足的条件条目.

    Attributes:
        and_combinators: 必须同时满足的条件。
    """

    and_combinators: Optional[
        list[
            GetCategoryProductRuleProductQuaListRequiredRuleOrCombinatorsAndCombinators
        ]
    ] = Field(None, description="必须同时满足的条件")


class GetCategoryProductRuleProductQuaListRequiredRule(BaseResponse):
    """填写规则.

    Attributes:
        rule_type: 规则类型。
        or_combinators: 可择一满足的条件。
    """

    rule_type: Optional[int] = Field(None, description="规则类型")
    or_combinators: Optional[
        list[GetCategoryProductRuleProductQuaListRequiredRuleOrCombinators]
    ] = Field(None, description="可择一满足的条件")


class GetCategoryProductRuleProductQuaList(BaseResponse):
    """资质信息条目.

    Attributes:
        id: 资质ID。
        tips: 资质的描述信息。
        name: 资质名称。
        required_rule: 填写规则。
    """

    id: Optional[int] = Field(None, description="资质ID")
    tips: Optional[str] = Field(None, description="资质的描述信息")
    name: Optional[str] = Field(None, description="资质名称")
    required_rule: Optional[GetCategoryProductRuleProductQuaListRequiredRule] = Field(
        None, description="填写规则"
    )


class GetCategoryProductRuleExtraServiceList(BaseResponse):
    """额外服务条目.

    Attributes:
        extra_service_name: 额外服务参数名。
        extra_service_type: 额外服务参数类型，select_one：单选，选项列表在value中。
        extra_service_value: 额外服务参数可选值。
    """

    extra_service_name: Optional[str] = Field(None, description="额外服务参数名")
    extra_service_type: Optional[str] = Field(
        None, description="额外服务参数类型，select_one：单选，选项列表在value中"
    )
    extra_service_value: Optional[str] = Field(None, description="额外服务参数可选值")


class GetCategoryProductRulePreSaleRuleDeliveryAfterPreSale(BaseResponse):
    """预售结束后发货规则.

    Attributes:
        presale_cycle_span: 预售结束后发货，预售周期最大可设置天数。
        min_delay_day: 预售结束后发货，最小发货延迟时间。
        max_delay_day: 预售结束后发货，最大发货延迟时间。
    """

    presale_cycle_span: Optional[JSONNumber] = Field(
        None, description="预售结束后发货，预售周期最大可设置天数"
    )
    min_delay_day: Optional[JSONNumber] = Field(
        None, description="预售结束后发货，最小发货延迟时间"
    )
    max_delay_day: Optional[JSONNumber] = Field(
        None, description="预售结束后发货，最大发货延迟时间"
    )


class GetCategoryProductRulePreSaleRuleDeliveryAfterPay(BaseResponse):
    """付款后发货规则.

    Attributes:
        min_delay_day: 付款后发货，最小发货延迟时间。
        max_delay_day: 付款后发货，最大发货延迟时间。
    """

    min_delay_day: Optional[JSONNumber] = Field(
        None, description="付款后发货，最小发货延迟时间"
    )
    max_delay_day: Optional[JSONNumber] = Field(
        None, description="付款后发货，最大发货延迟时间"
    )


class GetCategoryProductRulePreSaleRule(BaseResponse):
    """预售规则.

    Attributes:
        presale_switch: 是否支持预售。
        delivery_after_presale: 预售结束后发货规则。
        delivery_after_pay: 付款后发货规则。
        product_price_threshold: 商品价格最低要求。
    """

    presale_switch: Optional[bool] = Field(None, description="是否支持预售")
    delivery_after_presale: Optional[
        GetCategoryProductRulePreSaleRuleDeliveryAfterPreSale
    ] = Field(None, description="预售结束后发货规则")
    delivery_after_pay: Optional[GetCategoryProductRulePreSaleRuleDeliveryAfterPay] = (
        Field(None, description="付款后发货规则")
    )
    product_price_threshold: Optional[str] = Field(None, description="商品价格最低要求")


class GetCategoryProductRuleBrandInfo(BaseResponse):
    """品牌信息.

    Attributes:
        brand_id: 品牌ID。
        ch_name: 品牌中文名。
        en_name: 品牌英文名。
        is_in_category_brand_pool: 当前类目是否为定向类目时，品牌是否在当前类目品牌池内。
        is_brand_authorized: 店铺是否具备该品牌资质。
    """

    brand_id: Optional[str] = Field(None, description="品牌ID")
    ch_name: Optional[str] = Field(None, description="品牌中文名")
    en_name: Optional[str] = Field(None, description="品牌英文名")
    is_in_category_brand_pool: Optional[bool] = Field(
        None, description="当前类目是否为定向类目时，品牌是否在当前类目品牌池内"
    )
    is_brand_authorized: Optional[bool] = Field(
        None, description="店铺是否具备该品牌资质"
    )


class GetCategoryProductRuleRestrictedBrandList(BaseResponse):
    """类目可售品牌范围条目.

    Attributes:
        brand_id: 品牌ID。
        ch_name: 品牌中文名。
        en_name: 品牌英文名。
    """

    brand_id: Optional[str] = Field(None, description="品牌ID")
    ch_name: Optional[str] = Field(None, description="品牌中文名")
    en_name: Optional[str] = Field(None, description="品牌英文名")


class GetCategoryProductRuleResponse(BaseResponse):
    """获取类目下商品发布规则的响应数据.

    Attributes:
        info: 类目信息。
        product_attr_list: 产品属性。
        sale_attr_list: 销售属性。
        product_qua_list: 资质信息。
        floor_price: 价格下限，单位分，商品售价不可低于此价格。
        size_chart: 尺码表。
        product_requirement: 商品编辑要求。
        extra_service_list: 额外服务，对应 添加商品 extra_service里的参数。
        is_need_bar_code: 是否必填sku条形码。
        presale_rule: 预售规则。
        brand_info: 品牌信息，传入brand_id时会返回。
        is_directed_category: 当前类目是否为定向类目。
        restricted_brand_list: 类目可售品牌范围。
    """

    info: Optional[GetCategoryProductRuleInfo] = Field(None, description="类目信息")
    product_attr_list: Optional[list[GetCategoryProductRuleProductAttrList]] = Field(
        None, description="产品属性"
    )
    sale_attr_list: Optional[list[GetCategoryProductRuleSaleAttrList]] = Field(
        None, description="销售属性"
    )
    product_qua_list: Optional[list[GetCategoryProductRuleProductQuaList]] = Field(
        None, description="资质信息"
    )
    floor_price: Optional[int] = Field(
        None, description="价格下限，单位分，商品售价不可低于此价格"
    )
    size_chart: Optional[GetCategoryDetailAttrSizeChart] = Field(
        None, description="尺码表"
    )
    product_requirement: Optional[GetCategoryDetailAttrProductRequirement] = Field(
        None, description="商品编辑要求"
    )
    extra_service_list: Optional[list[GetCategoryProductRuleExtraServiceList]] = Field(
        None, description="额外服务，对应 添加商品 extra_service里的参数"
    )
    is_need_bar_code: Optional[bool] = Field(None, description="是否必填sku条形码")
    presale_rule: Optional[GetCategoryProductRulePreSaleRule] = Field(
        None, description="预售规则"
    )
    brand_info: Optional[GetCategoryProductRuleBrandInfo] = Field(
        None, description="品牌信息，传入brand_id时会返回"
    )
    is_directed_category: Optional[bool] = Field(
        None, description="当前类目是否为定向类目"
    )
    restricted_brand_list: Optional[list[GetCategoryProductRuleRestrictedBrandList]] = (
        Field(None, description="类目可售品牌范围")
    )


class AddSupplyProductData(BaseResponse):
    """新增供货商品的业务结果.

    Attributes:
        product_id: 货品ID。
        create_time: 创建时间。
    """

    product_id: Optional[int] = Field(None, description="货品ID")
    create_time: Optional[str] = Field(None, description="创建时间")


class AddSupplyProductResponse(BaseResponse):
    """添加货品的响应数据.

    Attributes:
        data: 返回数据。
    """

    data: Optional[AddSupplyProductData] = Field(None, description="返回数据")


class UpdateSupplyProductData(BaseResponse):
    """更新供货商品的业务结果.

    Attributes:
        product_id: 货品ID。
        update_time: 更新时间。
    """

    product_id: Optional[int] = Field(None, description="货品ID")
    update_time: Optional[str] = Field(None, description="更新时间")


class UpdateSupplyProductResponse(BaseResponse):
    """更新货品的响应数据.

    Attributes:
        data: 返回数据。
    """

    data: Optional[UpdateSupplyProductData] = Field(None, description="返回数据")


class GetSupplyProductProductHeadVideos(BaseResponse):
    """视频头图条目.

    Attributes:
        video_url: 视频url。
    """

    video_url: Optional[str] = Field(None, description="视频url")


class GetSupplyProductProductDescInfo(BaseResponse):
    """货品详情.

    Attributes:
        imgs: 详情图片。
        desc: 详情文本。
    """

    imgs: Optional[list[JSONValue]] = Field(None, description="详情图片")
    desc: Optional[str] = Field(None, description="详情文本")


class GetSupplyProductProductExpressInfo(BaseResponse):
    """运费信息.

    Attributes:
        template_id: 运费模板ID。
        weight: 重量(克)。
    """

    template_id: Optional[str] = Field(None, description="运费模板ID")
    weight: Optional[JSONNumber] = Field(None, description="重量(克)")


class GetSupplyProductProductExtraService(BaseResponse):
    """额外服务的字段.

    Attributes:
        seven_day_return: 七天无理由退货。
    """

    seven_day_return: Optional[JSONNumber] = Field(None, description="七天无理由退货")


class GetSupplyProductProductCats(BaseResponse):
    """类目条目.

    Attributes:
        cat_id: 类目ID。
    """

    cat_id: Optional[int] = Field(None, description="类目ID")


class GetSupplyProductProductAttrs(BaseResponse):
    """参数属性条目.

    Attributes:
        attr_key: 属性键。
        attr_value: 属性值。
    """

    attr_key: Optional[str] = Field(None, description="属性键")
    attr_value: Optional[str] = Field(None, description="属性值")


class GetSupplyProductProductProductQuaInfos(BaseResponse):
    """货品资质信息条目.

    Attributes:
        qua_id: 资质ID。
        qua_url: 资质图片url列表。
    """

    qua_id: Optional[int] = Field(None, description="资质ID")
    qua_url: Optional[list[JSONValue]] = Field(None, description="资质图片url列表")


class GetSupplyProductProductSkusPriceInfo(BaseResponse):
    """价格信息.

    Attributes:
        cost_price: 成本价（分）。
        suggest_retail_price: 建议零售价（分）。
        lowest_retail_price: 最低零售价（分）。
    """

    cost_price: Optional[int] = Field(None, description="成本价（分）")
    suggest_retail_price: Optional[int] = Field(None, description="建议零售价（分）")
    lowest_retail_price: Optional[int] = Field(None, description="最低零售价（分）")


class GetSupplyProductProductSkus(BaseResponse):
    """sku信息条目.

    Attributes:
        sku_id: SKU 标识。
        out_sku_id: 商家自定义skuID。
        thumb_img: sku小图。
        price_info: 价格信息。
        stock_num: 库存。
        sku_code: sku编码。
        bar_code: 条形码。
        sku_attrs: sku属性。
        status: 状态。
        sale_price: 销售价。
    """

    sku_id: Optional[int] = Field(None, description="skuID")
    out_sku_id: Optional[str] = Field(None, description="商家自定义skuID")
    thumb_img: Optional[str] = Field(None, description="sku小图")
    price_info: Optional[GetSupplyProductProductSkusPriceInfo] = Field(
        None, description="价格信息"
    )
    stock_num: Optional[int] = Field(None, description="库存")
    sku_code: Optional[str] = Field(None, description="sku编码")
    bar_code: Optional[str] = Field(None, description="条形码")
    sku_attrs: Optional[
        list[SupplyOrderGetSupplyOrderSupplyOrderDetailProductInfosSkuAttrs]
    ] = Field(None, description="sku属性")
    status: Optional[int] = Field(None, description="状态")
    sale_price: Optional[int] = Field(None, description="销售价")


class GetSupplyProductProductAfterSaleInfo(BaseResponse):
    """售后信息.

    Attributes:
        after_sale_address_id: 售后地址ID。
    """

    after_sale_address_id: Optional[str] = Field(None, description="售后地址ID")


class GetSupplyProductProductSizeChartSpecificationListValueList(BaseResponse):
    """规格值映射条目.

    Attributes:
        key: 尺码值。
        value: 非区间时的值。
        left: 区间左边界。
        right: 区间右边界。
    """

    key: Optional[str] = Field(None, description="尺码值")
    value: Optional[str] = Field(None, description="非区间时的值")
    left: Optional[str] = Field(None, description="区间左边界")
    right: Optional[str] = Field(None, description="区间右边界")


class GetSupplyProductProductSizeChartSpecificationList(BaseResponse):
    """尺码规格条目.

    Attributes:
        name: 规格名称。
        unit: 单位。
        is_range: 是否区间。
        value_list: 规格值映射列表。
    """

    name: Optional[str] = Field(None, description="规格名称")
    unit: Optional[str] = Field(None, description="单位")
    is_range: Optional[bool] = Field(None, description="是否区间")
    value_list: Optional[
        list[GetSupplyProductProductSizeChartSpecificationListValueList]
    ] = Field(None, description="规格值映射列表")


class GetSupplyProductProductSizeChart(BaseResponse):
    """尺码表信息.

    Attributes:
        enable: 是否启用。
        specification_list: 尺码规格列表。
    """

    enable: Optional[bool] = Field(None, description="是否启用")
    specification_list: Optional[
        list[GetSupplyProductProductSizeChartSpecificationList]
    ] = Field(None, description="尺码规格列表")


class GetSupplyProductProduct(BaseResponse):
    """货品线上数据.

    Attributes:
        product_id: 货品ID。
        out_product_id: 商家自定义货品ID。
        title: 标题。
        short_title: 短标题。
        after_sale_desc: 售后描述。协议字段为 aftersale_desc。
        head_imgs: 主图。
        head_videos: 视频头图。
        desc_info: 货品详情。
        deliver_method: 发货方式。
        express_info: 运费信息。
        extra_service: 额外服务。
        status: 货品状态。
        edit_status: 草稿状态。
        cats: 类目。
        attrs: 参数属性。
        spu_code: 货品编码。
        brand_id: 品牌ID。
        product_qua_infos: 货品资质信息。
        skus: sku信息。
        after_sale_info: 售后信息。
        size_chart: 尺码表信息。
        edit_time: 编辑时间。
        total_sold_num: 销量。
        min_price: 最低价格。
    """

    product_id: Optional[int] = Field(None, description="货品ID")
    out_product_id: Optional[str] = Field(None, description="商家自定义货品ID")
    title: Optional[str] = Field(None, description="标题")
    short_title: Optional[str] = Field(None, description="短标题")
    after_sale_desc: Optional[str] = Field(
        None, alias="aftersale_desc", description="售后描述"
    )
    head_imgs: Optional[list[str]] = Field(None, description="主图")
    head_videos: Optional[list[GetSupplyProductProductHeadVideos]] = Field(
        None, description="视频头图"
    )
    desc_info: Optional[GetSupplyProductProductDescInfo] = Field(
        None, description="货品详情"
    )
    deliver_method: Optional[JSONNumber] = Field(None, description="发货方式")
    express_info: Optional[GetSupplyProductProductExpressInfo] = Field(
        None, description="运费信息"
    )
    extra_service: Optional[GetSupplyProductProductExtraService] = Field(
        None, description="额外服务"
    )
    status: Optional[int] = Field(None, description="货品状态")
    edit_status: Optional[int] = Field(None, description="草稿状态")
    cats: Optional[list[GetSupplyProductProductCats]] = Field(None, description="类目")
    attrs: Optional[list[GetSupplyProductProductAttrs]] = Field(
        None, description="参数属性"
    )
    spu_code: Optional[str] = Field(None, description="货品编码")
    brand_id: Optional[int] = Field(None, description="品牌ID")
    product_qua_infos: Optional[list[GetSupplyProductProductProductQuaInfos]] = Field(
        None, description="货品资质信息"
    )
    skus: Optional[list[GetSupplyProductProductSkus]] = Field(
        None, description="sku信息"
    )
    after_sale_info: Optional[GetSupplyProductProductAfterSaleInfo] = Field(
        None, description="售后信息"
    )
    size_chart: Optional[GetSupplyProductProductSizeChart] = Field(
        None, description="尺码表信息"
    )
    edit_time: Optional[int] = Field(None, description="编辑时间")
    total_sold_num: Optional[int] = Field(None, description="销量")
    min_price: Optional[int] = Field(None, description="最低价格")


class GetSupplyProductEditProductSkus(BaseResponse):
    """sku信息条目.

    Attributes:
        sku_id: SKU 标识。
        out_sku_id: 商家自定义skuID。
        thumb_img: sku小图。
        price_info: 价格信息。
        stock_num: 库存。
        sku_code: sku编码。
        bar_code: 条形码。
        sku_attrs: sku属性。
        status: 状态。
    """

    sku_id: Optional[int] = Field(None, description="skuID")
    out_sku_id: Optional[str] = Field(None, description="商家自定义skuID")
    thumb_img: Optional[str] = Field(None, description="sku小图")
    price_info: Optional[GetSupplyProductProductSkusPriceInfo] = Field(
        None, description="价格信息"
    )
    stock_num: Optional[int] = Field(None, description="库存")
    sku_code: Optional[str] = Field(None, description="sku编码")
    bar_code: Optional[str] = Field(None, description="条形码")
    sku_attrs: Optional[
        list[SupplyOrderGetSupplyOrderSupplyOrderDetailProductInfosSkuAttrs]
    ] = Field(None, description="sku属性")
    status: Optional[int] = Field(None, description="状态")


class GetSupplyProductEditProduct(BaseResponse):
    """供货商品的编辑信息.

    Attributes:
        product_id: 货品ID。
        out_product_id: 商家自定义货品ID。
        title: 标题。
        short_title: 短标题。
        after_sale_desc: 售后描述。协议字段为 aftersale_desc。
        head_imgs: 主图。
        head_videos: 视频头图。
        desc_info: 货品详情。
        deliver_method: 发货方式。
        express_info: 运费信息。
        extra_service: 额外服务。
        status: 状态。
        edit_status: 草稿状态。
        cats: 类目。
        attrs: 参数属性。
        spu_code: 货品编码。
        brand_id: 品牌ID。
        product_qua_infos: 货品资质信息。
        skus: sku信息。
        after_sale_info: 售后信息。
        size_chart: 尺码表信息。
        edit_time: 编辑时间。
        total_sold_num: 销量。
    """

    product_id: Optional[int] = Field(None, description="货品ID")
    out_product_id: Optional[str] = Field(None, description="商家自定义货品ID")
    title: Optional[str] = Field(None, description="标题")
    short_title: Optional[str] = Field(None, description="短标题")
    after_sale_desc: Optional[str] = Field(
        None, alias="aftersale_desc", description="售后描述"
    )
    head_imgs: Optional[list[JSONValue]] = Field(None, description="主图")
    head_videos: Optional[list[GetSupplyProductProductHeadVideos]] = Field(
        None, description="视频头图"
    )
    desc_info: Optional[GetSupplyProductProductDescInfo] = Field(
        None, description="货品详情"
    )
    deliver_method: Optional[JSONNumber] = Field(None, description="发货方式")
    express_info: Optional[GetSupplyProductProductExpressInfo] = Field(
        None, description="运费信息"
    )
    extra_service: Optional[GetSupplyProductProductExtraService] = Field(
        None, description="额外服务"
    )
    status: Optional[int] = Field(None, description="状态")
    edit_status: Optional[int] = Field(None, description="草稿状态")
    cats: Optional[list[GetSupplyProductProductCats]] = Field(None, description="类目")
    attrs: Optional[list[GetSupplyProductProductAttrs]] = Field(
        None, description="参数属性"
    )
    spu_code: Optional[str] = Field(None, description="货品编码")
    brand_id: Optional[int] = Field(None, description="品牌ID")
    product_qua_infos: Optional[list[GetSupplyProductProductProductQuaInfos]] = Field(
        None, description="货品资质信息"
    )
    skus: Optional[list[GetSupplyProductEditProductSkus]] = Field(
        None, description="sku信息"
    )
    after_sale_info: Optional[GetSupplyProductProductAfterSaleInfo] = Field(
        None, description="售后信息"
    )
    size_chart: Optional[GetSupplyProductProductSizeChart] = Field(
        None, description="尺码表信息"
    )
    edit_time: Optional[int] = Field(None, description="编辑时间")
    total_sold_num: Optional[int] = Field(None, description="销量")


class GetSupplyProductResponse(BaseResponse):
    """获取货品详情的响应数据.

    Attributes:
        product: 货品线上数据，入参data_type==2时不返回该字段。
        edit_product: 货品草稿数据（结构同product），入参data_type==1时不返回该字段。
    """

    product: Optional[GetSupplyProductProduct] = Field(
        None, description="货品线上数据，入参data_type==2时不返回该字段"
    )
    edit_product: Optional[GetSupplyProductEditProduct] = Field(
        None,
        description="货品草稿数据（结构同product），入参data_type==1时不返回该字段",
    )


class GetSupplyProductListResponse(BaseResponse):
    """获取货品列表的响应数据.

    Attributes:
        product_ids: 货品id列表。
        next_key: 本次翻页的上下文，用于请求下一页。
        total_num: 货品总数。
    """

    product_ids: Optional[list[str]] = Field(None, description="货品id列表")
    next_key: Optional[str] = Field(
        None, description="本次翻页的上下文，用于请求下一页"
    )
    total_num: Optional[int] = Field(None, description="货品总数")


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


class GetCategoryProductRuleRequest(BaseRequest):
    """获取类目下商品发布规则的请求参数.

    Attributes:
        cat_id: 类目ID。
        release_mode: 发布模式。0: 普通模式；1: 极简模式。
        brand_id: 品牌ID。
    """

    cat_id: int = Field(description="类目ID。")
    release_mode: int = Field(description="发布模式。0: 普通模式；1: 极简模式。")
    brand_id: Optional[int] = Field(None, description="品牌ID。")


class AddSupplyProductRequest(BaseRequest):
    """添加货品的请求参数.

    Attributes:
        title: 货品标题，至少3个字符，最长120个字符。
        short_title: 货品短标题。
        out_product_id: 商家自定义货品ID。
        after_sale_desc: 售后描述。协议字段为 aftersale_desc。
        head_imgs: 货品头图，至少3张，最多9张（部分类目至少4张）。
        head_videos: 视频头图，目前仅支持一个。
        desc_info: 货品详情。
        cats: 三级类目信息，必须选到第三级类目。
        attrs: 货品参数属性。
        spu_code: 货品编码。
        brand_id: 品牌ID，无品牌则不填。
        product_qua_infos: 货品资质信息。
        skus: SKU列表，长度最少为1，最大为500。
        deliver_method: 发货方式。0=快递发货（默认），1=无需快递。
        express_info: 运费信息。
        extra_service: 额外的售后服务。
        after_sale_info: 售后/退货地址。
        size_chart: 尺码表信息。
        listing: 添加完成后是否立即上架。0=否（默认），1=是。
    """

    title: str = Field(
        min_length=3,
        max_length=120,
        description="货品标题，至少3个字符，最长120个字符。",
    )
    short_title: Optional[str] = Field(None, description="货品短标题。")
    out_product_id: Optional[str] = Field(None, description="商家自定义货品ID。")
    after_sale_desc: Optional[str] = Field(
        None, alias="aftersale_desc", description="售后描述。"
    )
    head_imgs: List[JSONValue] = Field(
        min_length=3,
        max_length=9,
        description="货品头图，至少3张，最多9张（部分类目至少4张）。",
    )
    head_videos: Optional[List[RequestObject[HeadVideosFields]]] = Field(
        None, description="视频头图，目前仅支持一个。"
    )
    desc_info: Optional[RequestObject[SupplyProductDescription]] = Field(
        None, description="货品详情。"
    )
    cats: List[RequestObject[CatsFields]] = Field(
        description="三级类目信息，必须选到第三级类目。"
    )
    attrs: Optional[List[RequestObject[AttrsFields]]] = Field(
        None, description="货品参数属性。"
    )
    spu_code: Optional[str] = Field(None, description="货品编码。")
    brand_id: Optional[int] = Field(None, description="品牌ID，无品牌则不填。")
    product_qua_infos: Optional[List[RequestObject[ProductQuaInfosFields]]] = Field(
        None, description="货品资质信息。"
    )
    skus: List[RequestObject[SkusFields]] = Field(
        min_length=1, max_length=500, description="SKU列表，长度最少为1，最大为500。"
    )
    deliver_method: Optional[int] = Field(
        0, description="发货方式。0=快递发货（默认），1=无需快递。"
    )
    express_info: Optional[RequestObject[ExpressInfoFields]] = Field(
        None, description="运费信息。"
    )
    extra_service: Optional[RequestObject[ExtraServiceFields]] = Field(
        None, description="额外的售后服务。"
    )
    after_sale_info: Optional[RequestObject[AfterSaleInfoFields]] = Field(
        None, description="售后/退货地址。"
    )
    size_chart: Optional[RequestObject[SizeChartFields]] = Field(
        None, description="尺码表信息。"
    )
    listing: Optional[int] = Field(
        0, description="添加完成后是否立即上架。0=否（默认），1=是。"
    )


class UpdateSupplyProductRequest(BaseRequest):
    """更新货品的请求参数.

    Attributes:
        product_id: 货品ID。
        title: 货品标题，至少3个字符，最长120个字符。
        short_title: 货品短标题。
        after_sale_desc: 售后描述。协议字段为 aftersale_desc。
        head_imgs: 货品头图，至少3张，最多9张（部分类目至少4张）。
        head_videos: 视频头图，目前仅支持一个。
        desc_info: 货品详情。
        cats: 三级类目信息，必须选到第三级类目。
        attrs: 货品参数属性。
        spu_code: 货品编码。
        brand_id: 品牌ID，无品牌则不填。
        product_qua_infos: 货品资质信息。
        skus: SKU列表，长度最少为1，最大为500。
        deliver_method: 发货方式。0=快递发货（默认），1=无需快递。
        express_info: 运费信息。
        extra_service: 额外的售后服务。
        after_sale_info: 售后/退货地址。
        size_chart: 尺码表信息。
        listing: 更新完成后是否立即上架。0=否（默认），1=是。
    """

    product_id: str = Field(description="货品ID。")
    title: str = Field(
        min_length=3,
        max_length=120,
        description="货品标题，至少3个字符，最长120个字符。",
    )
    short_title: Optional[str] = Field(None, description="货品短标题。")
    after_sale_desc: Optional[str] = Field(
        None, alias="aftersale_desc", description="售后描述。"
    )
    head_imgs: List[JSONValue] = Field(
        min_length=3,
        max_length=9,
        description="货品头图，至少3张，最多9张（部分类目至少4张）。",
    )
    head_videos: Optional[List[RequestObject[HeadVideosFields]]] = Field(
        None, description="视频头图，目前仅支持一个。"
    )
    desc_info: Optional[RequestObject[SupplyProductDescription]] = Field(
        None, description="货品详情。"
    )
    cats: List[RequestObject[CatsFields]] = Field(
        description="三级类目信息，必须选到第三级类目。"
    )
    attrs: Optional[List[RequestObject[AttrsFields]]] = Field(
        None, description="货品参数属性。"
    )
    spu_code: Optional[str] = Field(None, description="货品编码。")
    brand_id: Optional[int] = Field(None, description="品牌ID，无品牌则不填。")
    product_qua_infos: Optional[List[RequestObject[ProductQuaInfosFields]]] = Field(
        None, description="货品资质信息。"
    )
    skus: List[RequestObject[UpdateSupplyProductSkusFields]] = Field(
        min_length=1, max_length=500, description="SKU列表，长度最少为1，最大为500。"
    )
    deliver_method: Optional[int] = Field(
        0, description="发货方式。0=快递发货（默认），1=无需快递。"
    )
    express_info: Optional[RequestObject[ExpressInfoFields]] = Field(
        None, description="运费信息。"
    )
    extra_service: Optional[RequestObject[ExtraServiceFields]] = Field(
        None, description="额外的售后服务。"
    )
    after_sale_info: Optional[RequestObject[AfterSaleInfoFields]] = Field(
        None, description="售后/退货地址。"
    )
    size_chart: Optional[RequestObject[SizeChartFields]] = Field(
        None, description="尺码表信息。"
    )
    listing: Optional[int] = Field(
        0, description="更新完成后是否立即上架。0=否（默认），1=是。"
    )


class GetSupplyProductRequest(BaseRequest):
    """获取货品详情的请求参数.

    Attributes:
        product_id: 货品ID。
        data_type: 默认取1 1:获取线上数据 2:获取草稿数据 3:同时获取线上和草稿数据（注意：上架过的货品才有线上数据）。
    """

    product_id: str = Field(description="货品ID。")
    data_type: Optional[int] = Field(
        1,
        description="默认取1 1:获取线上数据 2:获取草稿数据 3:同时获取线上和草稿数据（注意：上架过的货品才有线上数据）。",
    )


class GetSupplyProductListRequest(BaseRequest):
    """获取货品列表的请求参数.

    Attributes:
        status: 货品状态，不填默认拉全部货品。
        page_size: 每页数量（默认10，不超过30）。
        next_key: 由上次请求返回，记录翻页的上下文。
    """

    status: Optional[int] = Field(None, description="货品状态，不填默认拉全部货品。")
    page_size: int = Field(10, le=30, description="每页数量（默认10，不超过30）。")
    next_key: Optional[str] = Field(
        None, description="由上次请求返回，记录翻页的上下文。"
    )


class DeleteSupplyProductRequest(BaseRequest):
    """删除货品的请求参数.

    Attributes:
        product_id: 货品ID。
    """

    product_id: str = Field(description="货品ID。")


class ListingSupplyProductRequest(BaseRequest):
    """上架货品的请求参数.

    Attributes:
        product_id: 货品ID。
    """

    product_id: str = Field(description="货品ID。")


class DelistingSupplyProductRequest(BaseRequest):
    """下架货品的请求参数.

    Attributes:
        product_id: 货品ID。
    """

    product_id: str = Field(description="货品ID。")


class CancelAuditSupplyProductRequest(BaseRequest):
    """撤回货品审核的请求参数.

    Attributes:
        product_id: 货品ID。
    """

    product_id: str = Field(description="货品ID。")


class UpdateSupplyProductAuditFreeRequest(BaseRequest):
    """免审更新货品的请求参数.

    Attributes:
        product_id: 货品ID。
        spu_code: 货品编码。
        skus: 需要进行更新的sku。
        express_info: 运费信息。
        extra_service: 额外服务。
        deliver_method: 发货方式：0-快递发货（默认），1-无需快递。
        after_sale_info: 售后/退货地址。
    """

    product_id: int = Field(description="货品ID。")
    spu_code: Optional[str] = Field(None, description="货品编码。")
    skus: List[RequestObject[UpdateSupplyProductAuditFreeSkusFields]] = Field(
        description="需要进行更新的sku。"
    )
    express_info: Optional[RequestObject[ExpressInfoFields]] = Field(
        None, description="运费信息。"
    )
    extra_service: Optional[RequestObject[ExtraServiceFields]] = Field(
        None, description="额外服务。"
    )
    deliver_method: Optional[int] = Field(
        0, description="发货方式：0-快递发货（默认），1-无需快递。"
    )
    after_sale_info: Optional[RequestObject[AfterSaleInfoFields]] = Field(
        None, description="售后/退货地址。"
    )


class ProductClassifyRequest(BaseRequest):
    """根据商品信息推荐类目的请求参数.

    Attributes:
        req_type: 请求类型。1=基于标题和主图推断商品类目，2=基于商品内容判断是否类目错放。
        title: 货品标题。
        head_imgs: 货品主图, 至少传入一个有效的头图 url。
        cat_id: 类目 id, 请求类型为 2 时必填。
    """

    req_type: int = Field(
        description="请求类型。1=基于标题和主图推断商品类目，2=基于商品内容判断是否类目错放。"
    )
    title: Optional[str] = Field(None, description="货品标题。")
    head_imgs: List[JSONValue] = Field(
        min_length=1, description="货品主图, 至少传入一个有效的头图 url。"
    )
    cat_id: Optional[str] = Field(None, description="类目 id, 请求类型为 2 时必填。")


class ExternalProductMapPingNewRequest(BaseRequest):
    """映射并推荐商品属性的请求参数.

    Attributes:
        cat_id: 叶子类目 id。
        external_category_name: 外部货品类目名称。
        head_imgs: 主图，至少传一张。
        detail_imgs: 详情图。
        title: 货品标题。
        external_attributes: 属性列表。
    """

    cat_id: int = Field(description="叶子类目 id。")
    external_category_name: Optional[str] = Field(
        None, description="外部货品类目名称。"
    )
    head_imgs: List[JSONValue] = Field(min_length=1, description="主图，至少传一张。")
    detail_imgs: Optional[List[JSONValue]] = Field(None, description="详情图。")
    title: str = Field(description="货品标题。")
    external_attributes: Optional[List[RequestObject[ExternalAttributesFields]]] = (
        Field(None, description="属性列表。")
    )
