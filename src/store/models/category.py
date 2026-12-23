"""微信小店商家与供货商共用的类目请求及响应模型."""

from typing import List, Optional, Union

from pydantic import Field

from ...core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestObject,
)
from ._shared import CategoryApplicationInfo


class Category(BaseResponse):
    """类目详情.

    Attributes:
        cat_id: 类目ID。
        name: 类目名称。
        f_cat_id: 父类目ID。
        level: 类目等级。
    """

    cat_id: Optional[Union[int, str]] = Field(None, description="类目ID")
    name: Optional[str] = Field(None, description="类目名称")
    f_cat_id: Optional[Union[int, str]] = Field(None, description="父类目ID")
    level: Optional[JSONNumber] = Field(None, description="类目等级")


class LicenseField(BaseResponse):
    """填写字段条目.

    Attributes:
        field_key: 填写字段类型，详见field_key枚举。
        field_name: 填写字段名称。
        info: 字段正则要求。
        is_necessary: 是否必填。
    """

    field_key: Optional[str] = Field(
        None, description="填写字段类型，详见field_key枚举"
    )
    field_name: Optional[str] = Field(None, description="填写字段名称")
    info: Optional[str] = Field(None, description="字段正则要求")
    is_necessary: Optional[JSONNumber] = Field(None, description="是否必填")


class CategoryLicense(BaseResponse):
    """证照条目.

    Attributes:
        id: 证照id。
        name: 证照名称。
        is_necessary: 是否必填。
        license_field_list: 填写字段。
    """

    id: Optional[int] = Field(None, description="证照id")
    name: Optional[str] = Field(None, description="证照名称")
    is_necessary: Optional[JSONNumber] = Field(None, description="是否必填")
    license_field_list: Optional[list[LicenseField]] = Field(
        None, description="填写字段"
    )


class LicenseGroup(BaseResponse):
    """证照信息条目.

    Attributes:
        license_group_id: 证照组id，证照组内的证照选一个填写提交即可。
        is_necessary: 是否必填。
        busi_license_desc: 证照组说明。
        license_list: 证照列表。
    """

    license_group_id: Optional[int] = Field(
        None, description="证照组id，证照组内的证照选一个填写提交即可"
    )
    is_necessary: Optional[JSONNumber] = Field(None, description="是否必填")
    busi_license_desc: Optional[str] = Field(None, description="证照组说明")
    license_list: Optional[list[CategoryLicense]] = Field(None, description="证照列表")


class CategoryQualification(BaseResponse):
    """资质详情.

    Attributes:
        qua_id: 资质ID。
        tips: 资质信息。
        mandatory: 该类目申请的时候是否一定要提交资质。
        cert_group_list: 证照信息。
        need_to_apply: 是否需要申请。
    """

    qua_id: Optional[Union[int, str]] = Field(None, description="资质ID")
    tips: Optional[str] = Field(None, description="资质信息")
    mandatory: Optional[bool] = Field(
        None, description="该类目申请的时候是否一定要提交资质"
    )
    cert_group_list: Optional[list[LicenseGroup]] = Field(None, description="证照信息")
    need_to_apply: Optional[bool] = Field(None, description="是否需要申请")


class ProductQualification(BaseResponse):
    """商品资质信息.

    Attributes:
        qua_id: 资质ID。
        need_to_apply: 该类目是否需要申请才能用。
        tips: 资质信息。
        mandatory: 申请此类目时是否必须提交资质证明。
    """

    qua_id: Optional[Union[int, str]] = Field(None, description="资质ID")
    need_to_apply: Optional[bool] = Field(None, description="该类目是否需要申请才能用")
    tips: Optional[str] = Field(None, description="资质信息")
    mandatory: Optional[bool] = Field(
        None, description="申请此类目时是否必须提交资质证明"
    )


class BrandQualification(BaseResponse):
    """品牌资质信息.

    Attributes:
        qua_id: 资质ID。
        need_to_apply: 申请此类目时是否必须提交资质证明。
        tips: 资质信息。
        mandatory: 申请此类目时是否必须提交资质证明。
    """

    qua_id: Optional[Union[int, str]] = Field(None, description="资质ID")
    need_to_apply: Optional[bool] = Field(
        None, description="申请此类目时是否必须提交资质证明"
    )
    tips: Optional[str] = Field(None, description="资质信息")
    mandatory: Optional[bool] = Field(
        None, description="申请此类目时是否必须提交资质证明"
    )


class ProductQualificationItem(BaseResponse):
    """商品资质条目.

    Attributes:
        qua_id: 资质ID。
        need_to_apply: 该类目是否需要申请才能用。
        tips: 资质的描述信息。
        mandatory: 申请此类目时是否必须提交资质证明。
        name: 资质名称。
    """

    qua_id: Optional[Union[int, str]] = Field(None, description="资质ID")
    need_to_apply: Optional[bool] = Field(None, description="该类目是否需要申请才能用")
    tips: Optional[str] = Field(None, description="资质的描述信息")
    mandatory: Optional[bool] = Field(
        None, description="申请此类目时是否必须提交资质证明"
    )
    name: Optional[str] = Field(None, description="资质名称")


class CategoryEntry(BaseResponse):
    """类目数据条目.

    Attributes:
        cat: 类目详情。
        qua: 资质详情。
        product_qua: 商品资质信息，将废弃，使用product_qua_list代替。
        brand_qua: 品牌资质信息。
        product_qua_list: 商品资质列表，替代product_qua。
        is_confidence_require_bad_must_pay: 放心买必须打开坏损包赔。
    """

    cat: Optional[Category] = Field(None, description="类目详情")
    qua: Optional[CategoryQualification] = Field(None, description="资质详情")
    product_qua: Optional[ProductQualification] = Field(
        None, description="商品资质信息，将废弃，使用product_qua_list代替"
    )
    brand_qua: Optional[BrandQualification] = Field(None, description="品牌资质信息")
    product_qua_list: Optional[list[ProductQualificationItem]] = Field(
        None, description="商品资质列表，替代product_qua"
    )
    is_confidence_require_bad_must_pay: Optional[bool] = Field(
        None, description="放心买必须打开坏损包赔"
    )


class CategoryGroup(BaseResponse):
    """旧类目信息条目.

    Attributes:
        cat_and_qua: 类目数据。
    """

    cat_and_qua: Optional[list[CategoryEntry]] = Field(None, description="类目数据")


class CategoryV2(BaseResponse):
    """类目详情.

    Attributes:
        cat_id: 类目ID。
        name: 类目名称。
        f_cat_id: 父类目ID。
        level: 类目等级。
        leaf: 是否为叶子类目（品类）。
    """

    cat_id: Optional[Union[int, str]] = Field(None, description="类目ID")
    name: Optional[str] = Field(None, description="类目名称")
    f_cat_id: Optional[Union[int, str]] = Field(None, description="父类目ID")
    level: Optional[JSONNumber] = Field(None, description="类目等级")
    leaf: Optional[bool] = Field(None, description="是否为叶子类目（品类）")


class CategoryQualificationV2(BaseResponse):
    """资质详情.

    Attributes:
        qua_id: 资质ID。
        need_to_apply: 该类目是否需要申请才能用。
        tips: 资质信息。
        mandatory: 该类目申请的时候是否一定要提交资质。
    """

    qua_id: Optional[Union[int, str]] = Field(None, description="资质ID")
    need_to_apply: Optional[bool] = Field(None, description="该类目是否需要申请才能用")
    tips: Optional[str] = Field(None, description="资质信息")
    mandatory: Optional[bool] = Field(
        None, description="该类目申请的时候是否一定要提交资质"
    )


class ProductQualificationV2(BaseResponse):
    """商品资质信息.

    Attributes:
        qua_id: 资质ID。
        need_to_apply: 该类目是否需要申请才能用。
        tips: 资质信息。
        mandatory: 申请此类目时是否必须提交资质证明。
    """

    qua_id: Optional[int] = Field(None, description="资质ID")
    need_to_apply: Optional[bool] = Field(None, description="该类目是否需要申请才能用")
    tips: Optional[str] = Field(None, description="资质信息")
    mandatory: Optional[bool] = Field(
        None, description="申请此类目时是否必须提交资质证明"
    )


class ProductQualificationItemV2(BaseResponse):
    """商品资质条目.

    Attributes:
        qua_id: 资质ID。
        need_to_apply: 该类目是否需要申请才能用。
        tips: 资质的描述信息。
        mandatory: 申请此类目时是否必须提交资质证明。
        name: 资质名称。
    """

    qua_id: Optional[int] = Field(None, description="资质ID")
    need_to_apply: Optional[bool] = Field(None, description="该类目是否需要申请才能用")
    tips: Optional[str] = Field(None, description="资质的描述信息")
    mandatory: Optional[bool] = Field(
        None, description="申请此类目时是否必须提交资质证明"
    )
    name: Optional[str] = Field(None, description="资质名称")


class CategoryEntryV2(BaseResponse):
    """类目数据条目.

    Attributes:
        cat: 类目详情。
        qua: 资质详情。
        product_qua: 商品资质信息，将废弃，使用product_qua_list代替。
        brand_qua: 品牌资质信息。
        product_qua_list: 商品资质列表，替代product_qua。
        is_confidence_require_bad_must_pay: 放心买必须打开坏损包赔。
    """

    cat: Optional[CategoryV2] = Field(None, description="类目详情")
    qua: Optional[CategoryQualificationV2] = Field(None, description="资质详情")
    product_qua: Optional[ProductQualificationV2] = Field(
        None, description="商品资质信息，将废弃，使用product_qua_list代替"
    )
    brand_qua: Optional[BrandQualification] = Field(None, description="品牌资质信息")
    product_qua_list: Optional[list[ProductQualificationItemV2]] = Field(
        None, description="商品资质列表，替代product_qua"
    )
    is_confidence_require_bad_must_pay: Optional[bool] = Field(
        None, description="放心买必须打开坏损包赔"
    )


class CategoryGroupV2(BaseResponse):
    """新类目信息条目.

    Attributes:
        cat_and_qua: 类目数据。
    """

    cat_and_qua: Optional[list[CategoryEntryV2]] = Field(None, description="类目数据")


class GetAllCategoryResponse(BaseResponse):
    """可用类目列表.

    Attributes:
        cats: 旧类目信息。
        cats_v2: 新类目信息。
    """

    cats: Optional[list[CategoryGroup]] = Field(None, description="旧类目信息")
    cats_v2: Optional[list[CategoryGroupV2]] = Field(None, description="新类目信息")


class CategoryInfo(BaseResponse):
    """类目信息.

    Attributes:
        cat_id: 类目ID。
        name: 类目名称。
    """

    cat_id: Optional[int] = Field(None, description="类目ID")
    name: Optional[str] = Field(None, description="类目名称")


class CategoryBrand(BaseResponse):
    """类目关联的品牌.

    Attributes:
        brand_id: 品牌ID。
    """

    brand_id: Optional[int] = Field(None, description="品牌ID")


class ProductAttribute(BaseResponse):
    """商品属性.

    Attributes:
        name: 类目必填项名称。
        type: 属性类型，string为自定义，select_one为多选一，该参数短期保留，用于兼容。
        value: 可选项列表，当type为：select_one/select_many时，为选项列表。
        is_required: 是否类目必填项。
        hint: 输入提示，请填写提示语。
        append_allowed: 允许添加选项，当type为select_one/select_many时，标识是否允许添加新选项（value中不存在的选项）。
        type_v2: 属性类型v2，共7种类型。
    """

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


class SaleAttribute(BaseResponse):
    """销售属性.

    Attributes:
        name: 类目必填项名称。
        type: 属性类型，string为自定义，select_one为多选一， 该参数短期保留，用于兼容。
        value: 可选项列表，当type为：select_one/select_many时，为选项列表。
        is_required: 是否类目必填项。
        hint: 输入提示，请填写提示语。
        append_allowed: 允许添加选项，当type为select_one/select_many时，标识是否允许添加新选项（value中不存在的选项）。
        type_v2: 属性类型v2，共7种类型。
    """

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


class TransactionFee(BaseResponse):
    """交易服务费规则.

    Attributes:
        basis_point: 类目实收的交易佣金比例，单位万分比。
        original_basis_point: 类目原始佣金比例，单位万分比。
        incentive_type: 佣金激励类型，0：无激励措施，1：新店佣金减免。
    """

    basis_point: Optional[JSONNumber] = Field(
        None, description="类目实收的交易佣金比例，单位万分比"
    )
    original_basis_point: Optional[JSONNumber] = Field(
        None, description="类目原始佣金比例，单位万分比"
    )
    incentive_type: Optional[int] = Field(
        None, description="佣金激励类型，0：无激励措施，1：新店佣金减免"
    )


class CouponRule(BaseResponse):
    """优惠券适用规则.

    Attributes:
        discount_ratio_limit: 最高的折扣比例，百分比, 0表示无限制。
        discount_limit: 最高的折扣金额，单位分，0表示无限制。
    """

    discount_ratio_limit: Optional[JSONNumber] = Field(
        None, description="最高的折扣比例，百分比, 0表示无限制"
    )
    discount_limit: Optional[int] = Field(
        None, description="最高的折扣金额，单位分，0表示无限制"
    )


class AddCategoryResponse(BaseResponse):
    """新增类目的处理结果.

    Attributes:
        audit_id: 审核单id。
    """

    audit_id: Optional[int] = Field(None, description="审核单id")


class CategoryPermission(BaseResponse):
    """店铺类目权限条目.

    Attributes:
        id: 类目id。
        status: 类目状态, 1生效中，2已失效。
        uneffective_reason: 失效原因。
        effective_time: 生效时间。
        uneffective_time: 失效时间。
        qua_id: 类目资质id。
    """

    id: Optional[int] = Field(None, description="类目id")
    status: Optional[int] = Field(None, description="类目状态, 1生效中，2已失效")
    uneffective_reason: Optional[str] = Field(None, description="失效原因")
    effective_time: Optional[int] = Field(None, description="生效时间")
    uneffective_time: Optional[int] = Field(None, description="失效时间")
    qua_id: Optional[int] = Field(None, description="类目资质id")


class GetCategoryRelationListResponse(BaseResponse):
    """类目关联关系列表.

    Attributes:
        list: 店铺类目权限列表。
    """

    list: Optional[List[CategoryPermission]] = Field(
        None, description="店铺类目权限列表"
    )


class GetCategoryDetailRequest(BaseRequest):
    """查询类目详情的参数.

    Attributes:
        cat_id: 品类ID（叶子类目ID）。
    """

    cat_id: int = Field(description="品类ID（叶子类目ID）。")


class AddCategoryRequest(BaseRequest):
    """新增类目的申请参数.

    Attributes:
        category_info: 商品类目信息。
    """

    category_info: RequestObject[CategoryApplicationInfo] = Field(
        description="商品类目信息。"
    )


class GetBizCatFlowListRequest(BaseRequest):
    """查询类目申请记录的参数.

    Attributes:
        is_filter_status: 是否过滤状态。
        status: 当is_filter_status = true时，过滤的状态。
        offset: 从首条记录起计算的分页偏移量。
        limit: 每次请求的记录数上限。
    """

    is_filter_status: bool = Field(description="是否过滤状态。")
    status: Optional[int] = Field(
        None, description="当is_filter_status = true时，过滤的状态。"
    )
    offset: int = Field(description="从首条记录起计算的分页偏移量。")
    limit: int = Field(description="每次请求的记录数上限。")


class GetBizCatFlowDetailRequest(BaseRequest):
    """查询类目申请详情的参数.

    Attributes:
        audit_id: 审核单id。
    """

    audit_id: int = Field(description="审核单id。")


class GetCategoryRelationListRequest(BaseRequest):
    """查询类目关系列表的参数.

    Attributes:
        is_filter_status: 是否过滤状态。
        status: 当is_filter_status = true时，过滤的状态。
    """

    is_filter_status: bool = Field(description="是否过滤状态。")
    status: Optional[int] = Field(
        None, description="当is_filter_status = true时，过滤的状态。"
    )


class GetCategoryRelationDetailRequest(BaseRequest):
    """查询类目关系详情的参数.

    Attributes:
        category_id: 类目 ID。
    """

    category_id: int = Field(description="类目 ID。")


class CancelAuditCategoryRequest(BaseRequest):
    """撤销类目审核的参数.

    Attributes:
        audit_id: 提交审核时返回的id，申请类目接口获得。
    """

    audit_id: str = Field(description="提交审核时返回的id，申请类目接口获得。")
