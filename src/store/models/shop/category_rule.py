"""微信小店类目规则的数据模型."""

from typing import List, Literal, Optional, Union

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
)
from ....core.models import StatusResponse as StatusResponse
from ._shared import (
    GetCategoryProductRuleProductRequirement,
    GetCategoryProductRuleSizeChart,
)


class GetCategoryRuleParams(BaseRequest):
    """获取保证金类目规则的查询参数.

    Attributes:
        rule_id: 规则id，保证金填 1。
    """

    rule_id: Literal[1] = Field(description="规则id，保证金填 1")


class GetDeliveryMethodCategoryRuleParams(BaseRequest):
    """获取发货方式类目规则的查询参数.

    Attributes:
        rule_id: 规则id，发货方式为2。
    """

    rule_id: Literal[2] = Field(description="规则id，发货方式为2")


class GetCategoryRuleResponse(BaseResponse):
    """获取保证金类目规则的响应数据.

    Attributes:
        deposit: 保证金，单位：分。
    """

    deposit: Optional[int] = Field(None, description="保证金，单位：分")


class GetDeliveryMethodCategoryRuleList(BaseResponse):
    """结果条目.

    Attributes:
        deliver_type: 发货方式。
        acct_type: 支持的账号类型。
    """

    deliver_type: Optional[int] = Field(None, description="发货方式")
    acct_type: Optional[list[JSONNumber]] = Field(None, description="支持的账号类型")


class GetDeliveryMethodCategoryRuleResponse(BaseResponse):
    """获取发货方式类目规则的响应数据.

    Attributes:
        list: 结果列表。
    """

    list: Optional[
        Union[
            List[GetDeliveryMethodCategoryRuleList], GetDeliveryMethodCategoryRuleList
        ]
    ] = Field(None, description="结果列表")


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
    size_chart: Optional[GetCategoryProductRuleSizeChart] = Field(
        None, description="尺码表"
    )
    product_requirement: Optional[GetCategoryProductRuleProductRequirement] = Field(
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


class GetCategoryRuleRequest(BaseRequest):
    """获取保证金类目规则的请求参数.

    Attributes:
        category_id: 类目id。
    """

    category_id: int = Field(description="类目id。")


class GetDeliveryMethodCategoryRuleRequest(BaseRequest):
    """获取发货方式类目规则的请求参数.

    Attributes:
        category_id: 类目id。
    """

    category_id: int = Field(description="类目id。")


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
