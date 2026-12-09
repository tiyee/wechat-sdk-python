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
    registrant: Optional[str]
    register_no: Optional[str]
    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]
    is_permanent: Optional[bool]
    register_certifications: Optional[list[JSONValue]]
    renew_certifications: Optional[list[JSONValue]]


class ApplicationDetailsFields(RequestFields, total=False):
    acceptance_time: Optional[JSONNumber]
    acceptance_certification: Optional[list[JSONValue]]
    acceptance_no: Optional[str]


class GrantInfoLv1Fields(RequestFields, total=False):
    grant_certifications: Optional[list[JSONValue]]
    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]
    is_permanent: Optional[bool]


class GrantInfoLv2Fields(RequestFields, total=False):
    grant_certifications: Optional[list[JSONValue]]
    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]
    is_permanent: Optional[bool]


class GrantInfoLv3Fields(RequestFields, total=False):
    grant_certifications: Optional[list[JSONValue]]
    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]
    is_permanent: Optional[bool]


class ContactInfoListFields(RequestFields, total=False):
    key: Optional[str]
    value: Optional[str]


class GrantDetailsFields(RequestFields, total=False):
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
    audit_id: Optional[Union[int, str]] = Field(
        None, description="审核单 ID，提交审核成功后返回"
    )


class GetAllBrandsLogicBrands(BaseResponse):
    brand_id: Optional[str] = Field(None, description="品牌库中的品牌编号")
    ch_name: Optional[str] = Field(None, description="品牌商标中文名")
    en_name: Optional[str] = Field(None, description="品牌商标英文名")


class GetAllBrandsLogicResponse(BaseResponse):
    brands: Optional[list[GetAllBrandsLogicBrands]] = Field(
        None, description="品牌库中的品牌信息"
    )
    next_key: Optional[str] = Field(
        None, description="本次翻页的上下文，用于请求下一页"
    )
    continue_flag: Optional[bool] = Field(None, description="是否还有下一页内容")


class GetBrandLogicBrandRegisterDetails(BaseResponse):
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
    acceptance_time: Optional[int] = Field(None, description="商标申请受理时间")
    acceptance_certification: Optional[list[JSONValue]] = Field(
        None, description="商标注册申请受理书 file_id"
    )
    acceptance_no: Optional[str] = Field(None, description="商标申请号")


class GetBrandLogicBrandGrantDetailsGrantInfoLv1(BaseResponse):
    grant_certifications: Optional[list[JSONValue]] = Field(
        None, description="（分级结构）品牌销售授权书的 file_id"
    )
    start_time: Optional[int] = Field(
        None, description="（分级结构）授权有效期开始时间"
    )
    end_time: Optional[int] = Field(None, description="（分级结构）授权有效期结束时间")
    is_permanent: Optional[bool] = Field(None, description="（分级结构）是否长期有效")


class GetBrandLogicBrandGrantDetailsGrantInfoLv2(BaseResponse):
    grant_certifications: Optional[list[JSONValue]] = Field(
        None, description="（分级结构）品牌销售授权书的 file_id"
    )
    start_time: Optional[int] = Field(
        None, description="（分级结构）授权有效期开始时间"
    )
    end_time: Optional[int] = Field(None, description="（分级结构）授权有效期结束时间")
    is_permanent: Optional[bool] = Field(None, description="（分级结构）是否长期有效")


class GetBrandLogicBrandGrantDetailsGrantInfoLv3(BaseResponse):
    grant_certifications: Optional[list[JSONValue]] = Field(
        None, description="（分级结构）品牌销售授权书的 file_id"
    )
    start_time: Optional[int] = Field(
        None, description="（分级结构）授权有效期开始时间"
    )
    end_time: Optional[int] = Field(None, description="（分级结构）授权有效期结束时间")
    is_permanent: Optional[bool] = Field(None, description="（分级结构）是否长期有效")


class GetBrandLogicBrandGrantDetailsContactInfoList(BaseResponse):
    key: Optional[str] = Field(None, description="联系方式类型，如联系电话")
    value: Optional[str] = Field(None, description="联系方式内容")


class GetBrandLogicBrandGrantDetails(BaseResponse):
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
    audit_id: Optional[int] = Field(None, description="审核单 ID")
    reject_reason: Optional[str] = Field(None, description="审核不通过原因")


class GetBrandLogicBrand(BaseResponse):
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
    brand: Optional[GetBrandLogicBrand] = Field(None, description="品牌资质详情")


class GetBrandListLogicBrands(BaseResponse):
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
    brands: Optional[list[GetBrandListLogicBrands]] = Field(
        None, description="品牌资质申请单列表"
    )
    total_num: Optional[int] = Field(None, description="符合条件的申请单总数")
    next_key: Optional[str] = Field(
        None, description="翻页游标，返回空表示已到最后一页"
    )


class UpdateBrandLogicResponse(BaseResponse):
    audit_id: Optional[Union[int, str]] = Field(
        None, description="审核单 ID，提交审核成功后返回"
    )


class GetValidBrandListLogicResponse(BaseResponse):
    brands: Optional[list[GetBrandListLogicBrands]] = Field(
        None, description="生效中的品牌资质列表"
    )
    total_num: Optional[int] = Field(None, description="符合条件的品牌资质总数")
    next_key: Optional[str] = Field(
        None, description="翻页游标，返回空表示已到最后一页"
    )


class AddBrandLogicRequest(BaseRequest):
    brand: RequestObject[BrandFields] = Field(description="品牌详情。")


class GetAllBrandsLogicRequest(BaseRequest):
    page_size: int = Field(10, le=50, description="每页数量，默认 10，不超过 50。")
    next_key: Optional[str] = Field(
        None,
        description="由上次请求返回，记录翻页的上下文，传入时会从上次返回的结果往后翻一页，不传则默认获取第一页数据。",
    )


class CancelAuditBrandLogicRequest(BaseRequest):
    brand_id: str = Field(description="品牌库中的品牌编号。")
    audit_id: str = Field(description="要撤销的审核单 ID，提交审核成功后返回。")


class DeleteBrandLogicRequest(BaseRequest):
    brand_id: str = Field(description="品牌库中的品牌编号。")


class GetBrandLogicRequest(BaseRequest):
    brand_id: str = Field(description="品牌库中的品牌编号。")


class GetBrandListLogicRequest(BaseRequest):
    page_size: int = Field(10, le=50, description="每页数量，默认 10，不超过 50。")
    status: Optional[int] = Field(
        0, description="品牌资质申请单状态筛选，不传或传 0 时返回全部。"
    )
    next_key: Optional[str] = Field(
        None,
        description="翻页游标，首次请求传空，后续传上一次返回的 next_key，当 next_key 返回空时表示已到最后一页。",
    )


class UpdateBrandLogicRequest(BaseRequest):
    brand: RequestObject[BrandFields] = Field(description="品牌详情。")


class GetValidBrandListLogicRequest(BaseRequest):
    page_size: int = Field(10, le=50, description="每页数量，默认 10，不超过 50。")
    next_key: Optional[str] = Field(
        None,
        description="翻页游标，由上次请求返回，传入时从上次返回的结果往后翻一页，不传则默认获取第一页。",
    )
