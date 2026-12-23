"""小程序 B2B 支付门店助手的数据模型."""

from typing import List, Optional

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


class RetailInfoListFields(RequestFields, total=False):
    """门店信息条目.

    Attributes:
        mobile_phone: 手机号码。
        retail_name: 门店名称。
        retail_type: 一级门店类型。
        sub_retail_type: 二级门店类型。
        address_province: 门店地址，省。
        address_city: 门店地址，市。
        address_region: 门店地址，区县。
        address_street: 门店地址，街道详细地址。
        registration_number: 营业执照注册号。
        biz_name: 企业名称。
        corporation_name: 法人姓名。
        latitude: 纬度。
        longitude: 经度。
        business_type: 一级主营商品。
        other_business_type: 二级主营商品。
    """

    mobile_phone: Optional[str]
    retail_name: Optional[str]
    retail_type: Optional[str]
    sub_retail_type: Optional[str]
    address_province: Optional[str]
    address_city: Optional[str]
    address_region: Optional[str]
    address_street: Optional[str]
    registration_number: Optional[str]
    biz_name: Optional[str]
    corporation_name: Optional[str]
    latitude: Optional[JSONNumber]
    longitude: Optional[JSONNumber]
    business_type: Optional[list[JSONValue]]
    other_business_type: Optional[str]


class BatchCreateRetailFailureRecordList(BaseResponse):
    """处理失败的记录条目.

    Attributes:
        mobile_phone: 手机号。
        registration_number: 营业执照注册号。
        failure_code: 失败原因代码。
    """

    mobile_phone: Optional[str] = Field(None, description="手机号")
    registration_number: Optional[str] = Field(None, description="营业执照注册号")
    failure_code: Optional[int] = Field(None, description="失败原因代码")


class BatchCreateRetailResponse(BaseResponse):
    """预录入门店信息的响应数据.

    Attributes:
        num_success: 成功处理的记录数。
        num_failure: 处理失败的记录数。
        failure_record_list: 处理失败的记录。
    """

    num_success: Optional[int] = Field(None, description="成功处理的记录数")
    num_failure: Optional[int] = Field(None, description="处理失败的记录数")
    failure_record_list: Optional[list[BatchCreateRetailFailureRecordList]] = Field(
        None, description="处理失败的记录"
    )


class GetRetailInfoStaffList(BaseResponse):
    """员工条目.

    Attributes:
        open_id: 管理员/员工 openid。
        role: 角色。1：管理员，2：员工。
        create_time: 员工加入时间，管理员无该字段。
    """

    open_id: Optional[str] = Field(
        None, alias="openid", description="管理员/员工 openid"
    )
    role: Optional[JSONNumber] = Field(None, description="角色。1：管理员，2：员工")
    create_time: Optional[int] = Field(None, description="员工加入时间，管理员无该字段")


class GetRetailInfoInfo(BaseResponse):
    """详细信息条目.

    Attributes:
        mobile_phone: 手机号码。
        retail_type: 门店类型。
        sub_retail_type: 门店子类型。
        retail_address: 门店地址。
        retail_name: 门店名称。
        identification: 身份标识。
        principal: 主体信息。
        legal_person_name: 法定代表人姓名。
        open_id: 用户在当前应用的 OpenID。协议字段为 openid。
        status: 门店状态。
        auth_time: 授权时间。
        grant_time: 授权时间。
        longitude: 经度。
        latitude: 纬度。
        business_type: 业务类型。
    """

    mobile_phone: Optional[str] = Field(None, description="手机号码")
    retail_type: Optional[str] = Field(None, description="门店类型")
    sub_retail_type: Optional[str] = Field(None, description="门店子类型")
    retail_address: Optional[str] = Field(None, description="门店地址")
    retail_name: Optional[str] = Field(None, description="门店名称")
    identification: Optional[str] = Field(None, description="身份标识")
    principal: Optional[str] = Field(None, description="主体信息")
    legal_person_name: Optional[str] = Field(None, description="法定代表人姓名")
    open_id: Optional[str] = Field(
        None, alias="openid", description="用户在当前应用的 OpenID"
    )
    status: Optional[int] = Field(None, description="门店状态")
    auth_time: Optional[int] = Field(None, description="授权时间")
    grant_time: Optional[int] = Field(None, description="授权时间")
    longitude: Optional[float] = Field(None, ge=-180, le=180, description="经度")
    latitude: Optional[float] = Field(None, ge=-90, le=90, description="纬度")
    business_type: Optional[list[str]] = Field(None, description="业务类型")


class GetRetailInfoResponse(BaseResponse):
    """门店信息查询的响应数据.

    Attributes:
        mobile_phone: 手机号。
        retail_type: 一级门店类型。
        sub_retail_type: 二级门店类型。
        retail_address: 门店地址。
        retail_name: 门店名称。
        identification: 营业执照注册号。
        principal: 企业名称。
        legal_person_name: 法人姓名。
        open_id: 门店管理员/员工 openid。
        role: 角色。1：管理员，2：员工。手机号查询时返回管理员。
        status: 认证状态。
        auth_time: 认证时间戳。
        grant_time: 授权时间戳。
        longitude: 经度。
        latitude: 纬度。
        business_type: 一级主营商品。
        other_business_type: 二级主营商品。
        staff_list: 员工列表，包含管理员。
        info: 详细信息。
    """

    mobile_phone: Optional[str] = Field(None, description="手机号")
    retail_type: Optional[str] = Field(None, description="一级门店类型")
    sub_retail_type: Optional[str] = Field(None, description="二级门店类型")
    retail_address: Optional[str] = Field(None, description="门店地址")
    retail_name: Optional[str] = Field(None, description="门店名称")
    identification: Optional[str] = Field(None, description="营业执照注册号")
    principal: Optional[str] = Field(None, description="企业名称")
    legal_person_name: Optional[str] = Field(None, description="法人姓名")
    open_id: Optional[str] = Field(
        None, alias="openid", description="门店管理员/员工 openid"
    )
    role: Optional[str] = Field(
        None, description="角色。1：管理员，2：员工。手机号查询时返回管理员"
    )
    status: Optional[int] = Field(None, description="认证状态")
    auth_time: Optional[int] = Field(None, description="认证时间戳")
    grant_time: Optional[int] = Field(None, description="授权时间戳")
    longitude: Optional[JSONNumber] = Field(None, ge=-180, le=180, description="经度")
    latitude: Optional[JSONNumber] = Field(None, ge=-90, le=90, description="纬度")
    business_type: Optional[list[JSONValue]] = Field(None, description="一级主营商品")
    other_business_type: Optional[str] = Field(None, description="二级主营商品")
    staff_list: Optional[list[GetRetailInfoStaffList]] = Field(
        None, description="员工列表，包含管理员"
    )
    info: Optional[list[GetRetailInfoInfo]] = Field(None, description="详细信息")


class GetRetailOpenIDListResponse(BaseResponse):
    """全量授权门店查询的响应数据.

    Attributes:
        open_id_list: openid 列表。协议字段为 openid_list。
        page_context: 分页上下文。
    """

    open_id_list: Optional[list[str]] = Field(
        None, alias="openid_list", description="openid 列表"
    )
    page_context: Optional[str] = Field(None, description="分页上下文")


class BatchCreateRetailRequest(BaseRequest):
    """预录入门店信息的请求参数.

    Attributes:
        retail_info_list: 门店信息列表。
    """

    retail_info_list: List[RequestObject[RetailInfoListFields]] = Field(
        description="门店信息列表。"
    )


class GetRetailInfoRequest(BaseRequest):
    """门店信息查询的请求参数.

    Attributes:
        open_id: 门店管理员/员工 openid。与手机号二选一，若都填写，优先使用 openid。
        mobile_phone: 手机号。
    """

    open_id: Optional[str] = Field(
        None,
        alias="openid",
        description="门店管理员/员工 openid。与手机号二选一，若都填写，优先使用 openid。",
    )
    mobile_phone: Optional[str] = Field(None, description="手机号。")


class GetRetailOpenIdListRequest(BaseRequest):
    """全量授权门店查询的请求参数.

    Attributes:
        limit: 分页拉取最大返回结果数。
        page_context: 分页上下文。
    """

    limit: int = Field(description="分页拉取最大返回结果数。")
    page_context: str = Field(description="分页上下文。")


class RetailBusinessApplyRequest(BaseRequest):
    """提交小程序 B2B 门店助手功能的开通申请的请求参数.

    Attributes:
        goods_type_list: 主营商品类型。
        goods_sale_list: 主要线下销售渠道。
        cover_num: 门店覆盖数。
        service_list: 所需服务类型。
        description: 小程序方案概述。
        contact_name: 联系人姓名。
        contact_phone: 联系人手机号。
        contact_email: 联系人邮箱。
    """

    goods_type_list: List[JSONValue] = Field(description="主营商品类型。")
    goods_sale_list: List[JSONValue] = Field(description="主要线下销售渠道。")
    cover_num: str = Field(description="门店覆盖数。")
    service_list: List[JSONValue] = Field(description="所需服务类型。")
    description: str = Field(description="小程序方案概述。")
    contact_name: str = Field(description="联系人姓名。")
    contact_phone: str = Field(description="联系人手机号。")
    contact_email: str = Field(description="联系人邮箱。")
