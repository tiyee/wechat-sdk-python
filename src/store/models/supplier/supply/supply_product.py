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
    video_url: Optional[str]


class CatsFields(RequestFields, total=False):
    cat_id: Optional[JSONNumber]


class ValueDetailListFields(RequestFields, total=False):
    attr_value_id: Optional[JSONNumber]
    attr_value_name: Optional[str]
    percent: Optional[str]


class AttrsFields(RequestFields, total=False):
    attr_key: Optional[str]
    attr_value: Optional[str]
    attr_id: Optional[JSONNumber]
    attr_value_id_list: Optional[list[JSONNumber]]
    value_detail_list: Optional[list[ValueDetailListFields]]
    input_form: Optional[JSONNumber]


class ProductQuaInfosFields(RequestFields, total=False):
    qua_id: Optional[JSONNumber]
    qua_url: Optional[list[JSONValue]]


class PriceInfoFields(RequestFields, total=False):
    cost_price: Optional[JSONNumber]
    suggest_retail_price: Optional[JSONNumber]
    lowest_retail_price: Optional[JSONNumber]


class SkuAttrsFields(RequestFields, total=False):
    attr_key: Optional[str]
    attr_value: Optional[str]
    attr_id: Optional[JSONNumber]
    attr_value_id_list: Optional[list[JSONNumber]]
    input_form: Optional[JSONNumber]


class SkusFields(RequestFields, total=False):
    out_sku_id: Optional[str]
    thumb_img: Optional[str]
    price_info: Optional[PriceInfoFields]
    stock_num: Optional[JSONNumber]
    sku_code: Optional[str]
    bar_code: Optional[str]
    sku_attrs: Optional[list[SkuAttrsFields]]


class ExpressInfoFields(RequestFields, total=False):
    template_id: Optional[JSONNumber]
    weight: Optional[JSONNumber]


class ExtraServiceFields(RequestFields, total=False):
    seven_day_return: Optional[JSONNumber]


class AfterSaleInfoFields(RequestFields, total=False):
    after_sale_address_id: Optional[JSONNumber]


class ValueListFields(RequestFields, total=False):
    key: Optional[str]
    value: Optional[str]
    left: Optional[str]
    right: Optional[str]


class SpecificationListFields(RequestFields, total=False):
    name: Optional[str]
    unit: Optional[str]
    is_range: Optional[bool]
    value_list: Optional[list[ValueListFields]]


class SizeChartFields(RequestFields, total=False):
    enable: Optional[bool]
    specification_list: Optional[list[SpecificationListFields]]


class StockDiffFields(RequestFields, total=False):
    diff_type: Optional[JSONNumber]
    num: Optional[JSONNumber]


class UpdateSupplyProductSkusFields(RequestFields, total=False):
    sku_id: Optional[JSONNumber]
    thumb_img: Optional[str]
    price_info: Optional[PriceInfoFields]
    stock_num: Optional[JSONNumber]
    stock_diff: Optional[StockDiffFields]
    sku_code: Optional[str]
    bar_code: Optional[str]
    sku_attrs: Optional[list[SkuAttrsFields]]


class UpdateSupplyProductAuditFreeSkusFields(RequestFields, total=False):
    sku_id: Optional[JSONNumber]
    sku_code: Optional[str]
    stock_diff: Optional[StockDiffFields]
    price_info: Optional[PriceInfoFields]
    is_delete: Optional[JSONNumber]
    status: Optional[JSONNumber]


class ExternalAttributesFields(RequestFields, total=False):
    key: Optional[str]
    value: Optional[str]


class SupplyProductDescription(RequestFields, total=False):
    imgs: Optional[Annotated[list[JSONValue], Field(min_length=1, max_length=20)]]


class GetCategoryProductRuleInfo(BaseResponse):
    cat_id: Optional[Union[int, str]] = Field(None, description="类目ID")
    name: Optional[str] = Field(None, description="类目名称")


class GetCategoryProductRuleProductAttrListRequiredRuleOrCombinatorsAndCombinatorsTextConditions(
    BaseResponse
):
    check_field: Optional[JSONNumber] = Field(None, description="检查的字段")
    oper_type: Optional[int] = Field(None, description="操作类型")
    keywords: Optional[list[JSONValue]] = Field(None, description="关键字列表")


class GetCategoryProductRuleProductAttrListRequiredRuleOrCombinatorsAndCombinators(
    BaseResponse
):
    combine_type: Optional[int] = Field(None, description="组合类型")
    text_conditions: Optional[
        list[
            GetCategoryProductRuleProductAttrListRequiredRuleOrCombinatorsAndCombinatorsTextConditions
        ]
    ] = Field(None, description="检查参数")


class GetCategoryProductRuleProductAttrListRequiredRuleOrCombinators(BaseResponse):
    and_combinators: Optional[
        GetCategoryProductRuleProductAttrListRequiredRuleOrCombinatorsAndCombinators
    ] = Field(None, description="规则组合, 关系固定为and")


class GetCategoryProductRuleProductAttrListRequiredRule(BaseResponse):
    rule_type: Optional[int] = Field(
        None, description="规则类型，1-必填 2-选填 3-条件必填，依赖or_combinators"
    )
    or_combinators: Optional[
        list[GetCategoryProductRuleProductAttrListRequiredRuleOrCombinators]
    ] = Field(None, description="规则组合, 关系固定为or")


class GetCategoryProductRuleProductAttrList(BaseResponse):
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
    check_field: Optional[int] = Field(None, description="核验字段")
    oper_type: Optional[int] = Field(None, description="操作类型")
    keywords: Optional[list[str]] = Field(None, description="关键词")


class GetCategoryProductRuleProductQuaListRequiredRuleOrCombinatorsAndCombinators(
    BaseResponse
):
    combine_type: Optional[int] = Field(None, description="组合类型")
    text_conditions: Optional[
        list[
            GetCategoryProductRuleProductQuaListRequiredRuleOrCombinatorsAndCombinatorsTextConditions
        ]
    ] = Field(None, description="文本匹配条件")


class GetCategoryProductRuleProductQuaListRequiredRuleOrCombinators(BaseResponse):
    and_combinators: Optional[
        list[
            GetCategoryProductRuleProductQuaListRequiredRuleOrCombinatorsAndCombinators
        ]
    ] = Field(None, description="必须同时满足的条件")


class GetCategoryProductRuleProductQuaListRequiredRule(BaseResponse):
    rule_type: Optional[int] = Field(None, description="规则类型")
    or_combinators: Optional[
        list[GetCategoryProductRuleProductQuaListRequiredRuleOrCombinators]
    ] = Field(None, description="可择一满足的条件")


class GetCategoryProductRuleProductQuaList(BaseResponse):
    id: Optional[int] = Field(None, description="资质ID")
    tips: Optional[str] = Field(None, description="资质的描述信息")
    name: Optional[str] = Field(None, description="资质名称")
    required_rule: Optional[GetCategoryProductRuleProductQuaListRequiredRule] = Field(
        None, description="填写规则"
    )


class GetCategoryProductRuleExtraServiceList(BaseResponse):
    extra_service_name: Optional[str] = Field(None, description="额外服务参数名")
    extra_service_type: Optional[str] = Field(
        None, description="额外服务参数类型，select_one：单选，选项列表在value中"
    )
    extra_service_value: Optional[str] = Field(None, description="额外服务参数可选值")


class GetCategoryProductRulePreSaleRuleDeliveryAfterPreSale(BaseResponse):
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
    min_delay_day: Optional[JSONNumber] = Field(
        None, description="付款后发货，最小发货延迟时间"
    )
    max_delay_day: Optional[JSONNumber] = Field(
        None, description="付款后发货，最大发货延迟时间"
    )


class GetCategoryProductRulePreSaleRule(BaseResponse):
    presale_switch: Optional[bool] = Field(None, description="是否支持预售")
    delivery_after_presale: Optional[
        GetCategoryProductRulePreSaleRuleDeliveryAfterPreSale
    ] = Field(None, description="预售结束后发货规则")
    delivery_after_pay: Optional[GetCategoryProductRulePreSaleRuleDeliveryAfterPay] = (
        Field(None, description="付款后发货规则")
    )
    product_price_threshold: Optional[str] = Field(None, description="商品价格最低要求")


class GetCategoryProductRuleBrandInfo(BaseResponse):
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
    brand_id: Optional[str] = Field(None, description="品牌ID")
    ch_name: Optional[str] = Field(None, description="品牌中文名")
    en_name: Optional[str] = Field(None, description="品牌英文名")


class GetCategoryProductRuleResponse(BaseResponse):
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
    product_id: Optional[int] = Field(None, description="货品ID")
    create_time: Optional[str] = Field(None, description="创建时间")


class AddSupplyProductResponse(BaseResponse):
    data: Optional[AddSupplyProductData] = Field(None, description="返回数据")


class UpdateSupplyProductData(BaseResponse):
    product_id: Optional[int] = Field(None, description="货品ID")
    update_time: Optional[str] = Field(None, description="更新时间")


class UpdateSupplyProductResponse(BaseResponse):
    data: Optional[UpdateSupplyProductData] = Field(None, description="返回数据")


class GetSupplyProductProductHeadVideos(BaseResponse):
    video_url: Optional[str] = Field(None, description="视频url")


class GetSupplyProductProductDescInfo(BaseResponse):
    imgs: Optional[list[JSONValue]] = Field(None, description="详情图片")
    desc: Optional[str] = Field(None, description="详情文本")


class GetSupplyProductProductExpressInfo(BaseResponse):
    template_id: Optional[str] = Field(None, description="运费模板ID")
    weight: Optional[JSONNumber] = Field(None, description="重量(克)")


class GetSupplyProductProductExtraService(BaseResponse):
    seven_day_return: Optional[JSONNumber] = Field(None, description="七天无理由退货")


class GetSupplyProductProductCats(BaseResponse):
    cat_id: Optional[int] = Field(None, description="类目ID")


class GetSupplyProductProductAttrs(BaseResponse):
    attr_key: Optional[str] = Field(None, description="属性键")
    attr_value: Optional[str] = Field(None, description="属性值")


class GetSupplyProductProductProductQuaInfos(BaseResponse):
    qua_id: Optional[int] = Field(None, description="资质ID")
    qua_url: Optional[list[JSONValue]] = Field(None, description="资质图片url列表")


class GetSupplyProductProductSkusPriceInfo(BaseResponse):
    cost_price: Optional[int] = Field(None, description="成本价（分）")
    suggest_retail_price: Optional[int] = Field(None, description="建议零售价（分）")
    lowest_retail_price: Optional[int] = Field(None, description="最低零售价（分）")


class GetSupplyProductProductSkus(BaseResponse):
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
    after_sale_address_id: Optional[str] = Field(None, description="售后地址ID")


class GetSupplyProductProductSizeChartSpecificationListValueList(BaseResponse):
    key: Optional[str] = Field(None, description="尺码值")
    value: Optional[str] = Field(None, description="非区间时的值")
    left: Optional[str] = Field(None, description="区间左边界")
    right: Optional[str] = Field(None, description="区间右边界")


class GetSupplyProductProductSizeChartSpecificationList(BaseResponse):
    name: Optional[str] = Field(None, description="规格名称")
    unit: Optional[str] = Field(None, description="单位")
    is_range: Optional[bool] = Field(None, description="是否区间")
    value_list: Optional[
        list[GetSupplyProductProductSizeChartSpecificationListValueList]
    ] = Field(None, description="规格值映射列表")


class GetSupplyProductProductSizeChart(BaseResponse):
    enable: Optional[bool] = Field(None, description="是否启用")
    specification_list: Optional[
        list[GetSupplyProductProductSizeChartSpecificationList]
    ] = Field(None, description="尺码规格列表")


class GetSupplyProductProduct(BaseResponse):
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
    product: Optional[GetSupplyProductProduct] = Field(
        None, description="货品线上数据，入参data_type==2时不返回该字段"
    )
    edit_product: Optional[GetSupplyProductEditProduct] = Field(
        None,
        description="货品草稿数据（结构同product），入参data_type==1时不返回该字段",
    )


class GetSupplyProductListResponse(BaseResponse):
    product_ids: Optional[list[str]] = Field(None, description="货品id列表")
    next_key: Optional[str] = Field(
        None, description="本次翻页的上下文，用于请求下一页"
    )
    total_num: Optional[int] = Field(None, description="货品总数")


class ProductClassifyCategoriesCatsCatInfo(BaseResponse):
    cat_id: Optional[Union[str, int]] = Field(None, description="类目 id")


class ProductClassifyCategoriesCats(BaseResponse):
    cat_info: Optional[ProductClassifyCategoriesCatsCatInfo] = Field(
        None, description="类目信息"
    )
    has_permission: Optional[bool] = Field(None, description="是否有该类目的权限")


class ProductClassifyCategories(BaseResponse):
    cats: Optional[
        Union[ProductClassifyCategoriesCats, list[ProductClassifyCategoriesCats]]
    ] = Field(None, description="推荐的多个多级类目信息，每个类目中包含商家是否有权限")


class ProductClassifyResponse(BaseResponse):
    categories: Optional[list[ProductClassifyCategories]] = Field(
        None, description="推荐的多个多级类目信息，每个类目中包含商家是否有权限"
    )
    wrong_cat: Optional[bool] = Field(
        None, description="是否类目错放，请求类型为 2 时才返回该字段"
    )


class ExternalProductMapPingNewAttributes(BaseResponse):
    key: Optional[str] = Field(None, description="属性 key")
    value: Optional[str] = Field(None, description="属性值")


class ExternalProductMapPingNewResponse(BaseResponse):
    attributes: Optional[list[ExternalProductMapPingNewAttributes]] = Field(
        None, description="映射属性结果"
    )


class GetCategoryProductRuleRequest(BaseRequest):
    cat_id: int = Field(description="类目ID。")
    release_mode: int = Field(description="发布模式。0: 普通模式；1: 极简模式。")
    brand_id: Optional[int] = Field(None, description="品牌ID。")


class AddSupplyProductRequest(BaseRequest):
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
    product_id: str = Field(description="货品ID。")
    data_type: Optional[int] = Field(
        1,
        description="默认取1 1:获取线上数据 2:获取草稿数据 3:同时获取线上和草稿数据（注意：上架过的货品才有线上数据）。",
    )


class GetSupplyProductListRequest(BaseRequest):
    status: Optional[int] = Field(None, description="货品状态，不填默认拉全部货品。")
    page_size: int = Field(10, le=30, description="每页数量（默认10，不超过30）。")
    next_key: Optional[str] = Field(
        None, description="由上次请求返回，记录翻页的上下文。"
    )


class DeleteSupplyProductRequest(BaseRequest):
    product_id: str = Field(description="货品ID。")


class ListingSupplyProductRequest(BaseRequest):
    product_id: str = Field(description="货品ID。")


class DelistingSupplyProductRequest(BaseRequest):
    product_id: str = Field(description="货品ID。")


class CancelAuditSupplyProductRequest(BaseRequest):
    product_id: str = Field(description="货品ID。")


class UpdateSupplyProductAuditFreeRequest(BaseRequest):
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
    req_type: int = Field(
        description="请求类型。1=基于标题和主图推断商品类目，2=基于商品内容判断是否类目错放。"
    )
    title: Optional[str] = Field(None, description="货品标题。")
    head_imgs: List[JSONValue] = Field(
        min_length=1, description="货品主图, 至少传入一个有效的头图 url。"
    )
    cat_id: Optional[str] = Field(None, description="类目 id, 请求类型为 2 时必填。")


class ExternalProductMapPingNewRequest(BaseRequest):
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
