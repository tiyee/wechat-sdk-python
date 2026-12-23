"""微信小店供货类目的数据模型."""

from typing import List, Optional

from pydantic import Field

from .....core.models import (
    BaseResponse,
    JSONNumber,
    JSONValue,
)
from .....core.models import StatusResponse as StatusResponse
from ... import category
from ._shared import (
    GetCategoryDetailAttrProductRequirement,
    GetCategoryDetailAttrSizeChart,
)

# Preserve public imports from the role-specific models module.
GetAllCategoryCatsCatAndQuaCat = category.Category
GetAllCategoryCatsCatAndQuaQuaCertGroupListLicenseListLicenseFieldList = (
    category.LicenseField
)
GetAllCategoryCatsCatAndQuaQuaCertGroupListLicenseList = category.CategoryLicense
GetAllCategoryCatsCatAndQuaQuaCertGroupList = category.LicenseGroup
GetAllCategoryCatsCatAndQuaQua = category.CategoryQualification
GetAllCategoryCatsCatAndQuaProductQua = category.ProductQualification
GetAllCategoryCatsCatAndQuaBrandQua = category.BrandQualification
GetAllCategoryCatsCatAndQuaProductQuaList = category.ProductQualificationItem
GetAllCategoryCatsCatAndQua = category.CategoryEntry
GetAllCategoryCats = category.CategoryGroup
GetAllCategoryCatsV2CatAndQuaCat = category.CategoryV2
GetAllCategoryCatsV2CatAndQuaQua = category.CategoryQualificationV2
GetAllCategoryCatsV2CatAndQuaProductQua = category.ProductQualificationV2
GetAllCategoryCatsV2CatAndQuaProductQuaList = category.ProductQualificationItemV2
GetAllCategoryCatsV2CatAndQua = category.CategoryEntryV2
GetAllCategoryCatsV2 = category.CategoryGroupV2
GetAllCategoryResponse = category.GetAllCategoryResponse
GetCategoryDetailInfo = category.CategoryInfo
GetCategoryDetailAttrBrandList = category.CategoryBrand
GetCategoryDetailAttrProductAttrList = category.ProductAttribute
GetCategoryDetailAttrSaleAttrList = category.SaleAttribute
GetCategoryDetailAttrTransactionFeeInfo = category.TransactionFee
GetCategoryDetailAttrCouponRule = category.CouponRule
AddCategoryResponse = category.AddCategoryResponse
GetCategoryRelationListList = category.CategoryPermission
GetCategoryRelationListResponse = category.GetCategoryRelationListResponse
GetCategoryDetailRequest = category.GetCategoryDetailRequest
AddCategoryRequest = category.AddCategoryRequest
GetBizCatFlowListRequest = category.GetBizCatFlowListRequest
GetBizCatFlowDetailRequest = category.GetBizCatFlowDetailRequest
GetCategoryRelationListRequest = category.GetCategoryRelationListRequest
GetCategoryRelationDetailRequest = category.GetCategoryRelationDetailRequest
CancelAuditCategoryRequest = category.CancelAuditCategoryRequest


class GetCategoryDetailAttr(BaseResponse):
    """属性信息.

    Attributes:
        shop_no_shipment: 是否支持虚拟发货。
        access_permit_required: 是否定向准入。
        pre_sale: 是否支持预售。
        seven_day_return: 是否必须支持7天无理由退货。
        brand_list: 定准类目品牌。
        deposit: 类目关联的保证金，单位分。
        product_attr_list: 产品属性，建议使用最新接口获取类目下商品发布规则。
        sale_attr_list: 销售属性，建议使用最新接口获取类目下商品发布规则。
        transaction_fee_info: 交易费信息。协议字段为 transactionfee_info。
        coupon_rule: 折扣规则。
        floor_price: 价格下限，单位分，商品售价不可低于此价格。
        confirm_receipt_days: 收货时间选项。
        is_limit_brand: 是否品牌定向准入，即该类目一定要有品牌。
        product_requirement: 商品编辑要求。
        size_chart: 尺码表。
        is_confidence_require_bad_must_pay: 放心买必须打开坏损包赔。
    """

    shop_no_shipment: Optional[bool] = Field(None, description="是否支持虚拟发货")
    access_permit_required: Optional[bool] = Field(None, description="是否定向准入")
    pre_sale: Optional[bool] = Field(None, description="是否支持预售")
    seven_day_return: Optional[bool] = Field(
        None, description="是否必须支持7天无理由退货"
    )
    brand_list: Optional[list[GetCategoryDetailAttrBrandList]] = Field(
        None, description="定准类目品牌"
    )
    deposit: Optional[int] = Field(None, description="类目关联的保证金，单位分")
    product_attr_list: Optional[list[GetCategoryDetailAttrProductAttrList]] = Field(
        None, description="产品属性，建议使用最新接口获取类目下商品发布规则"
    )
    sale_attr_list: Optional[list[GetCategoryDetailAttrSaleAttrList]] = Field(
        None, description="销售属性，建议使用最新接口获取类目下商品发布规则"
    )
    transaction_fee_info: Optional[GetCategoryDetailAttrTransactionFeeInfo] = Field(
        None, alias="transactionfee_info", description="交易费信息"
    )
    coupon_rule: Optional[GetCategoryDetailAttrCouponRule] = Field(
        None, description="折扣规则"
    )
    floor_price: Optional[int] = Field(
        None, description="价格下限，单位分，商品售价不可低于此价格"
    )
    confirm_receipt_days: Optional[list[JSONValue]] = Field(
        None, description="收货时间选项"
    )
    is_limit_brand: Optional[bool] = Field(
        None, description="是否品牌定向准入，即该类目一定要有品牌"
    )
    product_requirement: Optional[GetCategoryDetailAttrProductRequirement] = Field(
        None, description="商品编辑要求"
    )
    size_chart: Optional[GetCategoryDetailAttrSizeChart] = Field(
        None, description="尺码表"
    )
    is_confidence_require_bad_must_pay: Optional[bool] = Field(
        None, description="放心买必须打开坏损包赔"
    )


class GetCategoryDetailResponse(BaseResponse):
    """获取类目信息的响应数据.

    Attributes:
        info: 类目信息。
        attr: 属性信息。
        product_qua_list: 资质信息。
    """

    info: Optional[GetCategoryDetailInfo] = Field(None, description="类目信息")
    attr: Optional[GetCategoryDetailAttr] = Field(None, description="属性信息")
    product_qua_list: Optional[list[GetAllCategoryCatsV2CatAndQuaProductQuaList]] = (
        Field(None, description="资质信息")
    )


class GetCategoryRelationDetailAuditInfoLicenseGroupListLicenseLicenseFieldList(
    BaseResponse
):
    """证照填写字段条目.

    Attributes:
        key: 证照填写字段 key。
        value: 证照填写字段 value。
    """

    key: Optional[str] = Field(None, description="证照填写字段 key")
    value: Optional[str] = Field(None, description="证照填写字段 value")


class GetCategoryRelationDetailAuditInfoLicenseGroupListLicense(BaseResponse):
    """证照详情.

    Attributes:
        license_id: 证照 ID。
        file_id_list: 证照材料。
        license_field_list: 证照填写字段列表。
    """

    license_id: Optional[int] = Field(None, description="证照 ID")
    file_id_list: Optional[list[str]] = Field(None, description="证照材料")
    license_field_list: Optional[
        list[GetCategoryRelationDetailAuditInfoLicenseGroupListLicenseLicenseFieldList]
    ] = Field(None, description="证照填写字段列表")


class GetCategoryRelationDetailAuditInfoLicenseGroupList(BaseResponse):
    """证照信息条目.

    Attributes:
        license_group_id: 证照组 ID。
        license: 证照详情。
    """

    license_group_id: Optional[int] = Field(None, description="证照组 ID")
    license: Optional[GetCategoryRelationDetailAuditInfoLicenseGroupListLicense] = (
        Field(None, description="证照详情")
    )


class GetCategoryRelationDetailAuditInfo(BaseResponse):
    """审核材料的字段.

    Attributes:
        level3: 类目 ID。
        certificate: 资质资料。
        brand_list: 品牌列表。
        baobei_han: 报备函。协议字段为 baobeihan。
        jingying_zhengming: 经营证明。协议字段为 jingyingzhengming。
        jingying_pingtai: 经营平台。协议字段为 jingyingpingtai。
        zhanghao_mingcheng: 帐号名称。协议字段为 zhanghaomingcheng。
        ruzhu_zhizhi: 入驻证明。协议字段为 ruzhuzhizhi。
        daihuo_koubei: 带货口碑。协议字段为 daihuokoubei。
        jingying_liushui: 经营流水。协议字段为 jingyingliushui。
        buchong_cailiao: 补充材料。协议字段为 buchongcailiao。
        license_group_list: 证照信息。
        commitment_letter_list: 承诺函。
        account_link: 账号链接。
        is_new_apply_cat: 是否为新版证照组申请流程。
    """

    level3: Optional[JSONNumber] = Field(None, description="类目 ID")
    certificate: Optional[list[str]] = Field(None, description="资质资料")
    brand_list: Optional[list[GetCategoryDetailAttrBrandList]] = Field(
        None, description="品牌列表"
    )
    baobei_han: Optional[list[JSONValue]] = Field(
        None, alias="baobeihan", description="报备函"
    )
    jingying_zhengming: Optional[list[JSONValue]] = Field(
        None, alias="jingyingzhengming", description="经营证明"
    )
    jingying_pingtai: Optional[str] = Field(
        None, alias="jingyingpingtai", description="经营平台"
    )
    zhanghao_mingcheng: Optional[str] = Field(
        None, alias="zhanghaomingcheng", description="帐号名称"
    )
    ruzhu_zhizhi: Optional[list[JSONValue]] = Field(
        None, alias="ruzhuzhizhi", description="入驻证明"
    )
    daihuo_koubei: Optional[list[JSONValue]] = Field(
        None, alias="daihuokoubei", description="带货口碑"
    )
    jingying_liushui: Optional[list[JSONValue]] = Field(
        None, alias="jingyingliushui", description="经营流水"
    )
    buchong_cailiao: Optional[list[JSONValue]] = Field(
        None, alias="buchongcailiao", description="补充材料"
    )
    license_group_list: Optional[
        list[GetCategoryRelationDetailAuditInfoLicenseGroupList]
    ] = Field(None, description="证照信息")
    commitment_letter_list: Optional[list[JSONValue]] = Field(
        None, description="承诺函"
    )
    account_link: Optional[str] = Field(None, description="账号链接")
    is_new_apply_cat: Optional[bool] = Field(
        None, description="是否为新版证照组申请流程"
    )


class GetCategoryRelationDetailResponse(BaseResponse):
    """获取店铺的类目权限详情的响应数据.

    Attributes:
        category_id: 类目 ID。
        status: 类目状态。1=生效中，2=已失效。
        uneffective_reason: 失效原因。
        audit_info: 审核材料。
        effective_time: 生效时间。
        uneffective_time: 失效时间。
        qua_id: 类目资质 ID。
    """

    category_id: Optional[int] = Field(None, description="类目 ID")
    status: Optional[int] = Field(None, description="类目状态。1=生效中，2=已失效")
    uneffective_reason: Optional[str] = Field(None, description="失效原因")
    audit_info: Optional[GetCategoryRelationDetailAuditInfo] = Field(
        None, description="审核材料"
    )
    effective_time: Optional[int] = Field(None, description="生效时间")
    uneffective_time: Optional[int] = Field(None, description="失效时间")
    qua_id: Optional[int] = Field(None, description="类目资质 ID")


class GetBizCatFlowListListAuditInfo(BaseResponse):
    """审核材料的字段.

    Attributes:
        level3: 类目id。
        certificate: 资质资料。
        brand_list: 品牌列表。
        baobei_han: 报备函。协议字段为 baobeihan。
        jingying_zhengming: 经营证明。协议字段为 jingyingzhengming。
        jingying_pingtai: 经营平台。协议字段为 jingyingpingtai。
        zhanghao_mingcheng: 帐号名称。协议字段为 zhanghaomingcheng。
        ruzhu_zhizhi: 入驻证明。协议字段为 ruzhuzhizhi。
        daihuo_koubei: 带货口碑。协议字段为 daihuokoubei。
        jingying_liushui: 营流水。协议字段为 jingyingliushui。
        buchong_cailiao: 补充材料。协议字段为 buchongcailiao。
        license_group_list: 证照信息。
        commitment_letter_list: 承诺函。
        account_link: 账号链接。
        is_new_apply_cat: 是否为新版证照组申请流程。
        cats_v2: 商品类目信息。
    """

    level3: Optional[JSONNumber] = Field(None, description="类目id")
    certificate: Optional[list[JSONValue]] = Field(None, description="资质资料")
    brand_list: Optional[list[GetCategoryDetailAttrBrandList]] = Field(
        None, description="品牌列表"
    )
    baobei_han: Optional[list[JSONValue]] = Field(
        None, alias="baobeihan", description="报备函"
    )
    jingying_zhengming: Optional[list[JSONValue]] = Field(
        None, alias="jingyingzhengming", description="经营证明"
    )
    jingying_pingtai: Optional[str] = Field(
        None, alias="jingyingpingtai", description="经营平台"
    )
    zhanghao_mingcheng: Optional[str] = Field(
        None, alias="zhanghaomingcheng", description="帐号名称"
    )
    ruzhu_zhizhi: Optional[list[JSONValue]] = Field(
        None, alias="ruzhuzhizhi", description="入驻证明"
    )
    daihuo_koubei: Optional[list[JSONValue]] = Field(
        None, alias="daihuokoubei", description="带货口碑"
    )
    jingying_liushui: Optional[list[JSONValue]] = Field(
        None, alias="jingyingliushui", description="营流水"
    )
    buchong_cailiao: Optional[list[JSONValue]] = Field(
        None, alias="buchongcailiao", description="补充材料"
    )
    license_group_list: Optional[
        list[GetCategoryRelationDetailAuditInfoLicenseGroupList]
    ] = Field(None, description="证照信息")
    commitment_letter_list: Optional[list[JSONValue]] = Field(
        None, description="承诺函"
    )
    account_link: Optional[str] = Field(None, description="账号链接")
    is_new_apply_cat: Optional[bool] = Field(
        None, description="是否为新版证照组申请流程"
    )
    cats_v2: Optional[list[JSONValue]] = Field(None, description="商品类目信息")


class GetBizCatFlowListList(BaseResponse):
    """结果条目.

    Attributes:
        cat_id: 类目id。
        status: 审核单状态，1审核中，2审核驳回，3审核成功，4取消审核单。
        audit_id: 审核单id。
        qua_id: 资质id。
        create_time: 创建时间。
        update_time: 更新时间。
        audit_info: 审核材料。
        audit_time: 审核时间。
        audit_reason: 驳回原因。
    """

    cat_id: Optional[int] = Field(None, description="类目id")
    status: Optional[int] = Field(
        None, description="审核单状态，1审核中，2审核驳回，3审核成功，4取消审核单"
    )
    audit_id: Optional[int] = Field(None, description="审核单id")
    qua_id: Optional[int] = Field(None, description="资质id")
    create_time: Optional[int] = Field(None, description="创建时间")
    update_time: Optional[int] = Field(None, description="更新时间")
    audit_info: Optional[GetBizCatFlowListListAuditInfo] = Field(
        None, description="审核材料"
    )
    audit_time: Optional[int] = Field(None, description="审核时间")
    audit_reason: Optional[str] = Field(None, description="驳回原因")


class GetBizCatFlowListResponse(BaseResponse):
    """获取店铺的类目审核单列表的响应数据.

    Attributes:
        list: 结果列表。
    """

    list: Optional[List[GetBizCatFlowListList]] = Field(None, description="结果列表")


class GetBizCatFlowDetailInfo(BaseResponse):
    """类目审核单详情.

    Attributes:
        cat_id: 类目id。
        status: 审核单状态，1审核中，2审核驳回，3审核成功，4取消审核单。
        audit_id: 审核单id。
        qua_id: 资质id。
        create_time: 创建时间。
        update_time: 更新时间。
        audit_info: 审核材料。
        audit_time: 审核时间。
        audit_reason: 驳回原因。
    """

    cat_id: Optional[int] = Field(None, description="类目id")
    status: Optional[int] = Field(
        None, description="审核单状态，1审核中，2审核驳回，3审核成功，4取消审核单"
    )
    audit_id: Optional[int] = Field(None, description="审核单id")
    qua_id: Optional[int] = Field(None, description="资质id")
    create_time: Optional[int] = Field(None, description="创建时间")
    update_time: Optional[int] = Field(None, description="更新时间")
    audit_info: Optional[GetBizCatFlowListListAuditInfo] = Field(
        None, description="审核材料"
    )
    audit_time: Optional[int] = Field(None, description="审核时间")
    audit_reason: Optional[str] = Field(None, description="驳回原因")


class GetBizCatFlowDetailResponse(BaseResponse):
    """获取店铺的类目审核单详情的响应数据.

    Attributes:
        info: 类目审核单详情。
    """

    info: Optional[GetBizCatFlowDetailInfo] = Field(None, description="类目审核单详情")
