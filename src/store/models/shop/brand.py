"""微信小店品牌的数据模型."""

from typing import Optional, Union

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class RegisterDetailsFields(RequestFields, total=False):
    """商标注册详情.

    Attributes:
        registrant: 注册人。
        register_no: 注册编号。
        start_time: 开始时间。
        end_time: 结束时间。
        is_permanent: 是否永久有效。
        register_certifications: 注册证明材料。
        renew_certifications: 续期证明材料。
    """

    registrant: Optional[str]
    register_no: Optional[str]
    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]
    is_permanent: Optional[bool]
    register_certifications: Optional[list[JSONValue]]
    renew_certifications: Optional[list[JSONValue]]


class ApplicationDetailsFields(RequestFields, total=False):
    """商标申请详情.

    Attributes:
        acceptance_time: 验收时间。
        acceptance_certification: 验收凭证。
        acceptance_no: 验收单号。
    """

    acceptance_time: Optional[JSONNumber]
    acceptance_certification: Optional[list[JSONValue]]
    acceptance_no: Optional[str]


class GrantInfoLv1Fields(RequestFields, total=False):
    """一级授权资料.

    Attributes:
        grant_certifications: 授权证明材料。
        start_time: 开始时间。
        end_time: 结束时间。
        is_permanent: 是否永久有效。
    """

    grant_certifications: Optional[list[JSONValue]]
    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]
    is_permanent: Optional[bool]


class GrantInfoLv2Fields(RequestFields, total=False):
    """二级授权资料.

    Attributes:
        grant_certifications: 授权证明材料。
        start_time: 开始时间。
        end_time: 结束时间。
        is_permanent: 是否永久有效。
    """

    grant_certifications: Optional[list[JSONValue]]
    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]
    is_permanent: Optional[bool]


class GrantInfoLv3Fields(RequestFields, total=False):
    """三级授权资料.

    Attributes:
        grant_certifications: 授权证明材料。
        start_time: 开始时间。
        end_time: 结束时间。
        is_permanent: 是否永久有效。
    """

    grant_certifications: Optional[list[JSONValue]]
    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]
    is_permanent: Optional[bool]


class ContactInfoListFields(RequestFields, total=False):
    """联系人列表中的条目.

    Attributes:
        key: 字段键名。
        value: 字段值。
    """

    key: Optional[str]
    value: Optional[str]


class GrantDetailsFields(RequestFields, total=False):
    """品牌授权详情.

    Attributes:
        grant_certifications: 授权证明材料。
        grant_level: 授权层级。
        start_time: 开始时间。
        end_time: 结束时间。
        is_permanent: 是否永久有效。
        brand_owner_id_photos: 品牌所有人证件照片。
        use_split_grant_info: 是否拆分授权信息。
        grant_info_lv1: 一级授权信息。
        grant_info_lv2: 二级授权信息。
        grant_info_lv3: 三级授权信息。
        contact_info_list: 联系信息列表。
    """

    grant_certifications: Optional[list[JSONValue]]
    grant_level: Optional[JSONNumber]
    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]
    is_permanent: Optional[bool]
    brand_owner_id_photos: Optional[list[JSONValue]]
    use_split_grant_info: Optional[JSONNumber]
    grant_info_lv1: Optional[GrantInfoLv1Fields]
    grant_info_lv2: Optional[GrantInfoLv2Fields]
    grant_info_lv3: Optional[GrantInfoLv3Fields]
    contact_info_list: Optional[list[ContactInfoListFields]]


class BrandFields(RequestFields, total=False):
    """品牌详情.

    Attributes:
        brand_id: 品牌 ID。
        ch_name: 中文名称。
        en_name: 英文名称。
        classification_no: 分类编码。
        trade_mark_symbol: 商标标记。
        register_details: 注册详情。
        application_details: 申请详情。
        grant_type: 授权类型。
        grant_details: 授权详情。
    """

    brand_id: Optional[JSONNumber]
    ch_name: Optional[str]
    en_name: Optional[str]
    classification_no: Optional[str]
    trade_mark_symbol: Optional[JSONNumber]
    register_details: Optional[RegisterDetailsFields]
    application_details: Optional[ApplicationDetailsFields]
    grant_type: Optional[JSONNumber]
    grant_details: Optional[GrantDetailsFields]


class AddBrandLogicResponse(BaseResponse):
    """新增品牌资质的响应数据.

    Attributes:
        audit_id: 审核单 ID，提交审核成功后返回。
    """

    audit_id: Optional[Union[int, str]] = Field(
        None, description="审核单 ID，提交审核成功后返回"
    )


class GetAllBrandsLogicBrands(BaseResponse):
    """品牌库中的品牌信息条目.

    Attributes:
        brand_id: 品牌库中的品牌编号。
        ch_name: 品牌商标中文名。
        en_name: 品牌商标英文名。
    """

    brand_id: Optional[str] = Field(None, description="品牌库中的品牌编号")
    ch_name: Optional[str] = Field(None, description="品牌商标中文名")
    en_name: Optional[str] = Field(None, description="品牌商标英文名")


class GetAllBrandsLogicResponse(BaseResponse):
    """获取品牌库列表的响应数据.

    Attributes:
        brands: 品牌库中的品牌信息。
        next_key: 本次翻页的上下文，用于请求下一页。
        continue_flag: 是否还有下一页内容。
    """

    brands: Optional[list[GetAllBrandsLogicBrands]] = Field(
        None, description="品牌库中的品牌信息"
    )
    next_key: Optional[str] = Field(
        None, description="本次翻页的上下文，用于请求下一页"
    )
    continue_flag: Optional[bool] = Field(None, description="是否还有下一页内容")


class GetBrandLogicBrandRegisterDetails(BaseResponse):
    """注册信息.

    Attributes:
        registrant: 商标注册人。
        register_no: 商标注册号。
        start_time: 商标注册有效期开始时间。
        end_time: 商标注册有效期结束时间。
        is_permanent: 是否长期有效。
        register_certifications: 商标注册证的 file_id。
        renew_certifications: 变更 / 续展证明的 file_id。
    """

    registrant: Optional[str] = Field(None, description="商标注册人")
    register_no: Optional[str] = Field(None, description="商标注册号")
    start_time: Optional[int] = Field(None, description="商标注册有效期开始时间")
    end_time: Optional[int] = Field(None, description="商标注册有效期结束时间")
    is_permanent: Optional[bool] = Field(None, description="是否长期有效")
    register_certifications: Optional[list[str]] = Field(
        None, description="商标注册证的 file_id"
    )
    renew_certifications: Optional[list[str]] = Field(
        None, description="变更 / 续展证明的 file_id"
    )


class GetBrandLogicBrandApplicationDetails(BaseResponse):
    """申请信息.

    Attributes:
        acceptance_time: 商标申请受理时间。
        acceptance_certification: 商标注册申请受理书 file_id。
        acceptance_no: 商标申请号。
    """

    acceptance_time: Optional[int] = Field(None, description="商标申请受理时间")
    acceptance_certification: Optional[list[JSONValue]] = Field(
        None, description="商标注册申请受理书 file_id"
    )
    acceptance_no: Optional[str] = Field(None, description="商标申请号")


class GetBrandLogicBrandGrantDetailsGrantInfoLv1(BaseResponse):
    """一级结构的字段.

    Attributes:
        grant_certifications: （分级结构）品牌销售授权书的 file_id。
        start_time: （分级结构）授权有效期开始时间。
        end_time: （分级结构）授权有效期结束时间。
        is_permanent: （分级结构）是否长期有效。
    """

    grant_certifications: Optional[list[JSONValue]] = Field(
        None, description="（分级结构）品牌销售授权书的 file_id"
    )
    start_time: Optional[int] = Field(
        None, description="（分级结构）授权有效期开始时间"
    )
    end_time: Optional[int] = Field(None, description="（分级结构）授权有效期结束时间")
    is_permanent: Optional[bool] = Field(None, description="（分级结构）是否长期有效")


class GetBrandLogicBrandGrantDetailsGrantInfoLv2(BaseResponse):
    """二级结构的字段.

    Attributes:
        grant_certifications: （分级结构）品牌销售授权书的 file_id。
        start_time: （分级结构）授权有效期开始时间。
        end_time: （分级结构）授权有效期结束时间。
        is_permanent: （分级结构）是否长期有效。
    """

    grant_certifications: Optional[list[JSONValue]] = Field(
        None, description="（分级结构）品牌销售授权书的 file_id"
    )
    start_time: Optional[int] = Field(
        None, description="（分级结构）授权有效期开始时间"
    )
    end_time: Optional[int] = Field(None, description="（分级结构）授权有效期结束时间")
    is_permanent: Optional[bool] = Field(None, description="（分级结构）是否长期有效")


class GetBrandLogicBrandGrantDetailsGrantInfoLv3(BaseResponse):
    """三级结构的字段.

    Attributes:
        grant_certifications: （分级结构）品牌销售授权书的 file_id。
        start_time: （分级结构）授权有效期开始时间。
        end_time: （分级结构）授权有效期结束时间。
        is_permanent: （分级结构）是否长期有效。
    """

    grant_certifications: Optional[list[JSONValue]] = Field(
        None, description="（分级结构）品牌销售授权书的 file_id"
    )
    start_time: Optional[int] = Field(
        None, description="（分级结构）授权有效期开始时间"
    )
    end_time: Optional[int] = Field(None, description="（分级结构）授权有效期结束时间")
    is_permanent: Optional[bool] = Field(None, description="（分级结构）是否长期有效")


class GetBrandLogicBrandGrantDetailsContactInfoList(BaseResponse):
    """联系方式条目.

    Attributes:
        key: 联系方式类型，如联系电话。
        value: 联系方式内容。
    """

    key: Optional[str] = Field(None, description="联系方式类型，如联系电话")
    value: Optional[str] = Field(None, description="联系方式内容")


class GetBrandLogicBrandGrantDetails(BaseResponse):
    """品牌信息.

    Attributes:
        grant_certifications: （旧结构）品牌销售授权书的 file_id。
        grant_level: 授权级数，取值 1-3。
        start_time: （旧结构）授权有效期开始时间。
        end_time: （旧结构）授权有效期结束时间。
        is_permanent: （旧结构）是否长期有效。
        brand_owner_id_photos: 品牌权利人证件照的 file_id。
        use_split_grant_info: 是否使用分级授权书结构，大于 0 即使用。
        grant_info_lv1: 一级结构。
        grant_info_lv2: 二级结构。
        grant_info_lv3: 三级结构。
        contact_info_list: 联系方式。
    """

    grant_certifications: Optional[list[str]] = Field(
        None, description="（旧结构）品牌销售授权书的 file_id"
    )
    grant_level: Optional[JSONNumber] = Field(None, description="授权级数，取值 1-3")
    start_time: Optional[int] = Field(None, description="（旧结构）授权有效期开始时间")
    end_time: Optional[int] = Field(None, description="（旧结构）授权有效期结束时间")
    is_permanent: Optional[bool] = Field(None, description="（旧结构）是否长期有效")
    brand_owner_id_photos: Optional[list[str]] = Field(
        None, description="品牌权利人证件照的 file_id"
    )
    use_split_grant_info: Optional[JSONNumber] = Field(
        None, description="是否使用分级授权书结构，大于 0 即使用"
    )
    grant_info_lv1: Optional[GetBrandLogicBrandGrantDetailsGrantInfoLv1] = Field(
        None, description="一级结构"
    )
    grant_info_lv2: Optional[GetBrandLogicBrandGrantDetailsGrantInfoLv2] = Field(
        None, description="二级结构"
    )
    grant_info_lv3: Optional[GetBrandLogicBrandGrantDetailsGrantInfoLv3] = Field(
        None, description="三级结构"
    )
    contact_info_list: Optional[list[GetBrandLogicBrandGrantDetailsContactInfoList]] = (
        Field(None, description="联系方式")
    )


class GetBrandLogicBrandAuditResult(BaseResponse):
    """审核结果的字段.

    Attributes:
        audit_id: 审核单 ID。
        reject_reason: 审核不通过原因。
    """

    audit_id: Optional[int] = Field(None, description="审核单 ID")
    reject_reason: Optional[str] = Field(None, description="审核不通过原因")


class GetBrandLogicBrand(BaseResponse):
    """品牌资质详情.

    Attributes:
        brand_id: 品牌库中的品牌编号。
        ch_name: 品牌商标中文名。
        en_name: 品牌商标英文名。
        classification_no: 商标分类号，取值范围 1-45。
        trade_mark_symbol: 商标类型。
        register_details: 注册信息。
        application_details: 申请信息。
        grant_type: 商标授权类型。1=自有品牌，2=授权品牌。
        grant_details: 品牌信息。
        status: 品牌资质申请单状态。
        create_time: 创建时间。
        update_time: 更新时间。
        audit_result: 审核结果。
    """

    brand_id: Optional[Union[int, str]] = Field(None, description="品牌库中的品牌编号")
    ch_name: Optional[str] = Field(None, description="品牌商标中文名")
    en_name: Optional[str] = Field(None, description="品牌商标英文名")
    classification_no: Optional[str] = Field(
        None, description="商标分类号，取值范围 1-45"
    )
    trade_mark_symbol: Optional[JSONNumber] = Field(None, description="商标类型")
    register_details: Optional[GetBrandLogicBrandRegisterDetails] = Field(
        None, description="注册信息"
    )
    application_details: Optional[GetBrandLogicBrandApplicationDetails] = Field(
        None, description="申请信息"
    )
    grant_type: Optional[int] = Field(
        None, description="商标授权类型。1=自有品牌，2=授权品牌"
    )
    grant_details: Optional[GetBrandLogicBrandGrantDetails] = Field(
        None, description="品牌信息"
    )
    status: Optional[int] = Field(None, description="品牌资质申请单状态")
    create_time: Optional[int] = Field(None, description="创建时间")
    update_time: Optional[int] = Field(None, description="更新时间")
    audit_result: Optional[GetBrandLogicBrandAuditResult] = Field(
        None, description="审核结果"
    )


class GetBrandLogicResponse(BaseResponse):
    """获取品牌资质申请详情的响应数据.

    Attributes:
        brand: 品牌资质详情。
    """

    brand: Optional[GetBrandLogicBrand] = Field(None, description="品牌资质详情")


class GetBrandListLogicBrands(BaseResponse):
    """品牌资质申请单条目.

    Attributes:
        brand_id: 品牌库中的品牌编号。
        ch_name: 品牌商标中文名。
        en_name: 品牌商标英文名。
        classification_no: 商标分类号，取值范围 1-45。
        trade_mark_symbol: 商标类型。
        register_details: 注册信息。
        application_details: 申请信息。
        grant_type: 商标授权类型。1=自有品牌，2=授权品牌。
        grant_details: 品牌信息。
        status: 品牌资质申请单状态。
        create_time: 创建时间。
        update_time: 更新时间。
        audit_result: 审核结果。
    """

    brand_id: Optional[Union[int, str]] = Field(None, description="品牌库中的品牌编号")
    ch_name: Optional[str] = Field(None, description="品牌商标中文名")
    en_name: Optional[str] = Field(None, description="品牌商标英文名")
    classification_no: Optional[str] = Field(
        None, description="商标分类号，取值范围 1-45"
    )
    trade_mark_symbol: Optional[JSONNumber] = Field(None, description="商标类型")
    register_details: Optional[GetBrandLogicBrandRegisterDetails] = Field(
        None, description="注册信息"
    )
    application_details: Optional[GetBrandLogicBrandApplicationDetails] = Field(
        None, description="申请信息"
    )
    grant_type: Optional[int] = Field(
        None, description="商标授权类型。1=自有品牌，2=授权品牌"
    )
    grant_details: Optional[GetBrandLogicBrandGrantDetails] = Field(
        None, description="品牌信息"
    )
    status: Optional[int] = Field(None, description="品牌资质申请单状态")
    create_time: Optional[int] = Field(None, description="创建时间")
    update_time: Optional[int] = Field(None, description="更新时间")
    audit_result: Optional[GetBrandLogicBrandAuditResult] = Field(
        None, description="审核结果"
    )


class GetBrandListLogicResponse(BaseResponse):
    """获取品牌资质申请列表的响应数据.

    Attributes:
        brands: 品牌资质申请单列表。
        total_num: 符合条件的申请单总数。
        next_key: 翻页游标，返回空表示已到最后一页。
    """

    brands: Optional[list[GetBrandListLogicBrands]] = Field(
        None, description="品牌资质申请单列表"
    )
    total_num: Optional[int] = Field(None, description="符合条件的申请单总数")
    next_key: Optional[str] = Field(
        None, description="翻页游标，返回空表示已到最后一页"
    )


class UpdateBrandLogicResponse(BaseResponse):
    """更新品牌资质的响应数据.

    Attributes:
        audit_id: 审核单 ID，提交审核成功后返回。
    """

    audit_id: Optional[Union[int, str]] = Field(
        None, description="审核单 ID，提交审核成功后返回"
    )


class GetValidBrandListLogicResponse(BaseResponse):
    """获取生效中的品牌资质列表的响应数据.

    Attributes:
        brands: 生效中的品牌资质列表。
        total_num: 符合条件的品牌资质总数。
        next_key: 翻页游标，返回空表示已到最后一页。
    """

    brands: Optional[list[GetBrandListLogicBrands]] = Field(
        None, description="生效中的品牌资质列表"
    )
    total_num: Optional[int] = Field(None, description="符合条件的品牌资质总数")
    next_key: Optional[str] = Field(
        None, description="翻页游标，返回空表示已到最后一页"
    )


class AddBrandLogicRequest(BaseRequest):
    """新增品牌资质的请求参数.

    Attributes:
        brand: 品牌详情。
    """

    brand: RequestObject[BrandFields] = Field(description="品牌详情。")


class GetAllBrandsLogicRequest(BaseRequest):
    """获取品牌库列表的请求参数.

    Attributes:
        page_size: 每页数量，默认 10，不超过 50。
        next_key: 由上次请求返回，记录翻页的上下文，传入时会从上次返回的结果往后翻一页，不传则默认获取第一页数据。
    """

    page_size: int = Field(10, le=50, description="每页数量，默认 10，不超过 50。")
    next_key: Optional[str] = Field(
        None,
        description="由上次请求返回，记录翻页的上下文，传入时会从上次返回的结果往后翻一页，不传则默认获取第一页数据。",
    )


class CancelAuditBrandLogicRequest(BaseRequest):
    """撤回品牌资质审核的请求参数.

    Attributes:
        brand_id: 品牌库中的品牌编号。
        audit_id: 要撤销的审核单 ID，提交审核成功后返回。
    """

    brand_id: str = Field(description="品牌库中的品牌编号。")
    audit_id: str = Field(description="要撤销的审核单 ID，提交审核成功后返回。")


class DeleteBrandLogicRequest(BaseRequest):
    """删除品牌资质的请求参数.

    Attributes:
        brand_id: 品牌库中的品牌编号。
    """

    brand_id: str = Field(description="品牌库中的品牌编号。")


class GetBrandLogicRequest(BaseRequest):
    """获取品牌资质申请详情的请求参数.

    Attributes:
        brand_id: 品牌库中的品牌编号。
    """

    brand_id: str = Field(description="品牌库中的品牌编号。")


class GetBrandListLogicRequest(BaseRequest):
    """获取品牌资质申请列表的请求参数.

    Attributes:
        page_size: 每页数量，默认 10，不超过 50。
        status: 品牌资质申请单状态筛选，不传或传 0 时返回全部。
        next_key: 翻页游标，首次请求传空，后续传上一次返回的 next_key，当 next_key 返回空时表示已到最后一页。
    """

    page_size: int = Field(10, le=50, description="每页数量，默认 10，不超过 50。")
    status: Optional[int] = Field(
        0, description="品牌资质申请单状态筛选，不传或传 0 时返回全部。"
    )
    next_key: Optional[str] = Field(
        None,
        description="翻页游标，首次请求传空，后续传上一次返回的 next_key，当 next_key 返回空时表示已到最后一页。",
    )


class UpdateBrandLogicRequest(BaseRequest):
    """更新品牌资质的请求参数.

    Attributes:
        brand: 品牌详情。
    """

    brand: RequestObject[BrandFields] = Field(description="品牌详情。")


class GetValidBrandListLogicRequest(BaseRequest):
    """获取生效中的品牌资质列表的请求参数.

    Attributes:
        page_size: 每页数量，默认 10，不超过 50。
        next_key: 翻页游标，由上次请求返回，传入时从上次返回的结果往后翻一页，不传则默认获取第一页。
    """

    page_size: int = Field(10, le=50, description="每页数量，默认 10，不超过 50。")
    next_key: Optional[str] = Field(
        None,
        description="翻页游标，由上次请求返回，传入时从上次返回的结果往后翻一页，不传则默认获取第一页。",
    )
