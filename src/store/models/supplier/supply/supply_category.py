from typing import List, Optional, Union

from pydantic import Field

from wechat_sdk.core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestObject,
)
from wechat_sdk.core.models import StatusResponse as StatusResponse
from wechat_sdk.store.models._shared import CategoryApplicationInfo
from wechat_sdk.store.models.supplier.supply._shared import (
    GetCategoryDetailAttrProductRequirement,
    GetCategoryDetailAttrSizeChart,
)


class GetAllCategoryCatsCatAndQuaCat(BaseResponse):
    cat_id: Optional[Union[int, str]] = Field(None, description="类目ID")
    name: Optional[str] = Field(None, description="类目名称")
    f_cat_id: Optional[Union[int, str]] = Field(None, description="父类目ID")
    level: Optional[JSONNumber] = Field(None, description="类目等级")


class GetAllCategoryCatsCatAndQuaQuaCertGroupListLicenseListLicenseFieldList(
    BaseResponse
):
    field_key: Optional[str] = Field(
        None, description="填写字段类型，详见field_key枚举"
    )
    field_name: Optional[str] = Field(None, description="填写字段名称")
    info: Optional[str] = Field(None, description="字段正则要求")
    is_necessary: Optional[JSONNumber] = Field(None, description="是否必填")


class GetAllCategoryCatsCatAndQuaQuaCertGroupListLicenseList(BaseResponse):
    id: Optional[int] = Field(None, description="证照id")
    name: Optional[str] = Field(None, description="证照名称")
    is_necessary: Optional[JSONNumber] = Field(None, description="是否必填")
    license_field_list: Optional[
        list[GetAllCategoryCatsCatAndQuaQuaCertGroupListLicenseListLicenseFieldList]
    ] = Field(None, description="填写字段")


class GetAllCategoryCatsCatAndQuaQuaCertGroupList(BaseResponse):
    license_group_id: Optional[int] = Field(
        None, description="证照组id，证照组内的证照选一个填写提交即可"
    )
    is_necessary: Optional[JSONNumber] = Field(None, description="是否必填")
    busi_license_desc: Optional[str] = Field(None, description="证照组说明")
    license_list: Optional[
        list[GetAllCategoryCatsCatAndQuaQuaCertGroupListLicenseList]
    ] = Field(None, description="证照列表")


class GetAllCategoryCatsCatAndQuaQua(BaseResponse):
    qua_id: Optional[Union[int, str]] = Field(None, description="资质ID")
    tips: Optional[str] = Field(None, description="资质信息")
    mandatory: Optional[bool] = Field(
        None, description="该类目申请的时候是否一定要提交资质"
    )
    cert_group_list: Optional[list[GetAllCategoryCatsCatAndQuaQuaCertGroupList]] = (
        Field(None, description="证照信息")
    )
    need_to_apply: Optional[bool] = Field(None, description="是否需要申请")


class GetAllCategoryCatsCatAndQuaProductQua(BaseResponse):
    qua_id: Optional[Union[int, str]] = Field(None, description="资质ID")
    need_to_apply: Optional[bool] = Field(None, description="该类目是否需要申请才能用")
    tips: Optional[str] = Field(None, description="资质信息")
    mandatory: Optional[bool] = Field(
        None, description="申请此类目时是否必须提交资质证明"
    )


class GetAllCategoryCatsCatAndQuaBrandQua(BaseResponse):
    qua_id: Optional[Union[int, str]] = Field(None, description="资质ID")
    need_to_apply: Optional[bool] = Field(
        None, description="申请此类目时是否必须提交资质证明"
    )
    tips: Optional[str] = Field(None, description="资质信息")
    mandatory: Optional[bool] = Field(
        None, description="申请此类目时是否必须提交资质证明"
    )


class GetAllCategoryCatsCatAndQuaProductQuaList(BaseResponse):
    qua_id: Optional[Union[int, str]] = Field(None, description="资质ID")
    need_to_apply: Optional[bool] = Field(None, description="该类目是否需要申请才能用")
    tips: Optional[str] = Field(None, description="资质的描述信息")
    mandatory: Optional[bool] = Field(
        None, description="申请此类目时是否必须提交资质证明"
    )
    name: Optional[str] = Field(None, description="资质名称")


class GetAllCategoryCatsCatAndQua(BaseResponse):
    cat: Optional[GetAllCategoryCatsCatAndQuaCat] = Field(None, description="类目详情")
    qua: Optional[GetAllCategoryCatsCatAndQuaQua] = Field(None, description="资质详情")
    product_qua: Optional[GetAllCategoryCatsCatAndQuaProductQua] = Field(
        None, description="商品资质信息，将废弃，使用product_qua_list代替"
    )
    brand_qua: Optional[GetAllCategoryCatsCatAndQuaBrandQua] = Field(
        None, description="品牌资质信息"
    )
    product_qua_list: Optional[list[GetAllCategoryCatsCatAndQuaProductQuaList]] = Field(
        None, description="商品资质列表，替代product_qua"
    )
    is_confidence_require_bad_must_pay: Optional[bool] = Field(
        None, description="放心买必须打开坏损包赔"
    )


class GetAllCategoryCats(BaseResponse):
    cat_and_qua: Optional[list[GetAllCategoryCatsCatAndQua]] = Field(
        None, description="类目数据"
    )


class GetAllCategoryCatsV2CatAndQuaCat(BaseResponse):
    cat_id: Optional[Union[int, str]] = Field(None, description="类目ID")
    name: Optional[str] = Field(None, description="类目名称")
    f_cat_id: Optional[Union[int, str]] = Field(None, description="父类目ID")
    level: Optional[JSONNumber] = Field(None, description="类目等级")
    leaf: Optional[bool] = Field(None, description="是否为叶子类目（品类）")


class GetAllCategoryCatsV2CatAndQuaQua(BaseResponse):
    qua_id: Optional[Union[int, str]] = Field(None, description="资质ID")
    need_to_apply: Optional[bool] = Field(None, description="该类目是否需要申请才能用")
    tips: Optional[str] = Field(None, description="资质信息")
    mandatory: Optional[bool] = Field(
        None, description="该类目申请的时候是否一定要提交资质"
    )


class GetAllCategoryCatsV2CatAndQuaProductQua(BaseResponse):
    qua_id: Optional[int] = Field(None, description="资质ID")
    need_to_apply: Optional[bool] = Field(None, description="该类目是否需要申请才能用")
    tips: Optional[str] = Field(None, description="资质信息")
    mandatory: Optional[bool] = Field(
        None, description="申请此类目时是否必须提交资质证明"
    )


class GetAllCategoryCatsV2CatAndQuaProductQuaList(BaseResponse):
    qua_id: Optional[int] = Field(None, description="资质ID")
    need_to_apply: Optional[bool] = Field(None, description="该类目是否需要申请才能用")
    tips: Optional[str] = Field(None, description="资质的描述信息")
    mandatory: Optional[bool] = Field(
        None, description="申请此类目时是否必须提交资质证明"
    )
    name: Optional[str] = Field(None, description="资质名称")


class GetAllCategoryCatsV2CatAndQua(BaseResponse):
    cat: Optional[GetAllCategoryCatsV2CatAndQuaCat] = Field(
        None, description="类目详情"
    )
    qua: Optional[GetAllCategoryCatsV2CatAndQuaQua] = Field(
        None, description="资质详情"
    )
    product_qua: Optional[GetAllCategoryCatsV2CatAndQuaProductQua] = Field(
        None, description="商品资质信息，将废弃，使用product_qua_list代替"
    )
    brand_qua: Optional[GetAllCategoryCatsCatAndQuaBrandQua] = Field(
        None, description="品牌资质信息"
    )
    product_qua_list: Optional[list[GetAllCategoryCatsV2CatAndQuaProductQuaList]] = (
        Field(None, description="商品资质列表，替代product_qua")
    )
    is_confidence_require_bad_must_pay: Optional[bool] = Field(
        None, description="放心买必须打开坏损包赔"
    )


class GetAllCategoryCatsV2(BaseResponse):
    cat_and_qua: Optional[list[GetAllCategoryCatsV2CatAndQua]] = Field(
        None, description="类目数据"
    )


class GetAllCategoryResponse(BaseResponse):
    cats: Optional[list[GetAllCategoryCats]] = Field(None, description="旧类目信息")
    cats_v2: Optional[list[GetAllCategoryCatsV2]] = Field(
        None, description="新类目信息"
    )


class GetCategoryDetailInfo(BaseResponse):
    cat_id: Optional[int] = Field(None, description="类目ID")
    name: Optional[str] = Field(None, description="类目名称")


class GetCategoryDetailAttrBrandList(BaseResponse):
    brand_id: Optional[int] = Field(None, description="品牌ID")


class GetCategoryDetailAttrProductAttrList(BaseResponse):
    name: Optional[str] = Field(None, description="类目必填项名称")
    type: Optional[str] = Field(
        None,
        description="属性类型，string为自定义，select_one为多选一，该参数短期保留，用于兼容",
    )
    value: Optional[str] = Field(
        None, description="可选项列表，当type为：select_one/select_many时，为选项列表"
    )
    is_required: Optional[bool] = Field(None, description="是否类目必填项")
    hint: Optional[str] = Field(None, description="输入提示，请填写提示语")
    append_allowed: Optional[bool] = Field(
        None,
        description="允许添加选项，当type为select_one/select_many时，标识是否允许添加新选项（value中不存在的选项）",
    )
    type_v2: Optional[str] = Field(None, description="属性类型v2，共7种类型")


class GetCategoryDetailAttrSaleAttrList(BaseResponse):
    name: Optional[str] = Field(None, description="类目必填项名称")
    type: Optional[str] = Field(
        None,
        description="属性类型，string为自定义，select_one为多选一， 该参数短期保留，用于兼容",
    )
    value: Optional[str] = Field(
        None, description="可选项列表，当type为：select_one/select_many时，为选项列表"
    )
    is_required: Optional[bool] = Field(None, description="是否类目必填项")
    hint: Optional[str] = Field(None, description="输入提示，请填写提示语")
    append_allowed: Optional[bool] = Field(
        None,
        description="允许添加选项，当type为select_one/select_many时，标识是否允许添加新选项（value中不存在的选项）",
    )
    type_v2: Optional[str] = Field(None, description="属性类型v2，共7种类型")


class GetCategoryDetailAttrTransactionFeeInfo(BaseResponse):
    basis_point: Optional[JSONNumber] = Field(
        None, description="类目实收的交易佣金比例，单位万分比"
    )
    original_basis_point: Optional[JSONNumber] = Field(
        None, description="类目原始佣金比例，单位万分比"
    )
    incentive_type: Optional[int] = Field(
        None, description="佣金激励类型，0：无激励措施，1：新店佣金减免"
    )


class GetCategoryDetailAttrCouponRule(BaseResponse):
    discount_ratio_limit: Optional[JSONNumber] = Field(
        None, description="最高的折扣比例，百分比, 0表示无限制"
    )
    discount_limit: Optional[int] = Field(
        None, description="最高的折扣金额，单位分，0表示无限制"
    )


class GetCategoryDetailAttr(BaseResponse):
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
    info: Optional[GetCategoryDetailInfo] = Field(None, description="类目信息")
    attr: Optional[GetCategoryDetailAttr] = Field(None, description="属性信息")
    product_qua_list: Optional[list[GetAllCategoryCatsV2CatAndQuaProductQuaList]] = (
        Field(None, description="资质信息")
    )


class AddCategoryResponse(BaseResponse):
    audit_id: Optional[int] = Field(None, description="审核单id")


class GetCategoryRelationListList(BaseResponse):
    id: Optional[int] = Field(None, description="类目id")
    status: Optional[int] = Field(None, description="类目状态, 1生效中，2已失效")
    uneffective_reason: Optional[str] = Field(None, description="失效原因")
    effective_time: Optional[int] = Field(None, description="生效时间")
    uneffective_time: Optional[int] = Field(None, description="失效时间")
    qua_id: Optional[int] = Field(None, description="类目资质id")


class GetCategoryRelationListResponse(BaseResponse):
    list: Optional[List[GetCategoryRelationListList]] = Field(
        None, description="店铺类目权限列表"
    )


class GetCategoryRelationDetailAuditInfoLicenseGroupListLicenseLicenseFieldList(
    BaseResponse
):
    key: Optional[str] = Field(None, description="证照填写字段 key")
    value: Optional[str] = Field(None, description="证照填写字段 value")


class GetCategoryRelationDetailAuditInfoLicenseGroupListLicense(BaseResponse):
    license_id: Optional[int] = Field(None, description="证照 ID")
    file_id_list: Optional[list[str]] = Field(None, description="证照材料")
    license_field_list: Optional[
        list[GetCategoryRelationDetailAuditInfoLicenseGroupListLicenseLicenseFieldList]
    ] = Field(None, description="证照填写字段列表")


class GetCategoryRelationDetailAuditInfoLicenseGroupList(BaseResponse):
    license_group_id: Optional[int] = Field(None, description="证照组 ID")
    license: Optional[GetCategoryRelationDetailAuditInfoLicenseGroupListLicense] = (
        Field(None, description="证照详情")
    )


class GetCategoryRelationDetailAuditInfo(BaseResponse):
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
    list: Optional[List[GetBizCatFlowListList]] = Field(None, description="结果列表")


class GetBizCatFlowDetailInfo(BaseResponse):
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
    info: Optional[GetBizCatFlowDetailInfo] = Field(None, description="类目审核单详情")


class GetCategoryDetailRequest(BaseRequest):
    cat_id: int = Field(description="品类ID（叶子类目ID）。")


class AddCategoryRequest(BaseRequest):
    category_info: RequestObject[CategoryApplicationInfo] = Field(
        description="商品类目信息。"
    )


class CancelAuditCategoryRequest(BaseRequest):
    audit_id: str = Field(description="提交审核时返回的id，申请类目接口获得。")


class GetCategoryRelationListRequest(BaseRequest):
    is_filter_status: bool = Field(description="是否过滤状态。")
    status: Optional[int] = Field(
        None, description="当is_filter_status = true时，过滤的状态。"
    )


class GetCategoryRelationDetailRequest(BaseRequest):
    category_id: int = Field(description="类目 ID。")


class GetBizCatFlowListRequest(BaseRequest):
    is_filter_status: bool = Field(description="是否过滤状态。")
    status: Optional[int] = Field(
        None, description="当is_filter_status = true时，过滤的状态。"
    )
    offset: int = Field(description="从首条记录起计算的分页偏移量。")
    limit: int = Field(description="每次请求的记录数上限。")


class GetBizCatFlowDetailRequest(BaseRequest):
    audit_id: int = Field(description="审核单id。")
