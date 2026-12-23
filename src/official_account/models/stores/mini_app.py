"""公众号门店小程序的数据模型."""

from typing import Annotated, List, Optional, Union

from pydantic import AliasChoices, Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    text_width,
)
from ....core.models import StatusResponse as StatusResponse


class AddEntityShopData(BaseResponse):
    """新增信息.

    Attributes:
        audit_id: 审核id。
    """

    audit_id: Optional[int] = Field(None, description="审核id")


class AddEntityShopResponse(BaseResponse):
    """将实体门店添加到门店小程序的响应数据.

    Attributes:
        data: 新增信息。
    """

    data: Optional[AddEntityShopData] = Field(None, description="新增信息")


class CreateNewPoiIdData(BaseResponse):
    """数据.

    Attributes:
        base_id: 审核单id。
        rich_id: 门店资料标识。
    """

    base_id: Optional[int] = Field(None, description="审核单id")
    rich_id: Optional[int] = Field(None, description="门店资料标识")


class CreateNewPoiIdResponse(BaseResponse):
    """在腾讯地图中创建门店地点的响应数据.

    Attributes:
        data: 数据。
    """

    data: Optional[CreateNewPoiIdData] = Field(None, description="数据")


class GetDistrictListResultLocation(BaseResponse):
    """坐标的字段.

    Attributes:
        lat: 纬度坐标。
        lng: 经度坐标。
    """

    lat: Optional[Union[str, float]] = Field(None, description="纬度坐标")
    lng: Optional[Union[str, float]] = Field(None, description="经度坐标")


class GetDistrictListResult(BaseResponse):
    """数据内容条目.

    Attributes:
        id: 区域id，也叫做 districtid。
        name: 省市区简要名称。
        full_name: 省市区完整名称。协议字段为 fullname。
        pinyin: 省市区拼音列表。
        location: 坐标。
        cidx: 下属地区所有id，可通过此id获取下属地区。
    """

    id: Optional[str] = Field(None, description="区域id，也叫做 districtid")
    name: Optional[str] = Field(None, description="省市区简要名称")
    full_name: Optional[str] = Field(
        None, alias="fullname", description="省市区完整名称"
    )
    pinyin: Optional[list[str]] = Field(None, description="省市区拼音列表")
    location: Optional[GetDistrictListResultLocation] = Field(None, description="坐标")
    cidx: Optional[list[int]] = Field(
        None, description="下属地区所有id，可通过此id获取下属地区"
    )


class GetDistrictListResponse(BaseResponse):
    """查询门店地址所需的省、市、区信息的响应数据.

    Attributes:
        status: 状态码。
        message: 状态描述。
        data_version: 数据版本。
        result: 数据内容，此数组是二维数组，分别代表省市区的信息。
    """

    status: Optional[int] = Field(None, description="状态码")
    message: Optional[str] = Field(None, description="状态描述")
    data_version: Optional[str] = Field(None, description="数据版本")
    result: Optional[list[list[GetDistrictListResult]]] = Field(
        None, description="数据内容，此数组是二维数组，分别代表省市区的信息"
    )


class GetWxaStoreAuditInfoData(BaseResponse):
    """审核结果的字段.

    Attributes:
        audit_id: 审核单id。
        status: 审核状态，0：未提交审核，1：审核成功，2：审核中，3：审核失败，4：管理员拒绝。
        reason: 审核状态为3或者4时，reason列出审核失败的原因。
    """

    audit_id: Optional[int] = Field(None, description="审核单id")
    status: Optional[int] = Field(
        None,
        description="审核状态，0：未提交审核，1：审核成功，2：审核中，3：审核失败，4：管理员拒绝",
    )
    reason: Optional[Union[JSONNumber, str]] = Field(
        None, description="审核状态为3或者4时，reason列出审核失败的原因"
    )


class GetWxaStoreAuditInfoResponse(BaseResponse):
    """查询门店小程序的审核结果的响应数据.

    Attributes:
        data: 审核结果。
    """

    data: Optional[GetWxaStoreAuditInfoData] = Field(None, description="审核结果")


class GetWxaStoreCateListDataAllCategoryInfoCategoriesQualifyExterListInnerList(
    BaseResponse
):
    """分组内的资质条件条目.

    Attributes:
        name: 资质名称。
    """

    name: Optional[str] = Field(None, description="资质名称")


class GetWxaStoreCateListDataAllCategoryInfoCategoriesQualifyExterList(BaseResponse):
    """资质条件分组条目.

    Attributes:
        inner_list: 分组内的资质条件。
    """

    inner_list: Optional[
        list[GetWxaStoreCateListDataAllCategoryInfoCategoriesQualifyExterListInnerList]
    ] = Field(None, description="分组内的资质条件")


class GetWxaStoreCateListDataAllCategoryInfoCategoriesQualify(BaseResponse):
    """类目资质要求的字段.

    Attributes:
        exter_list: 资质条件分组。
    """

    exter_list: Optional[
        list[GetWxaStoreCateListDataAllCategoryInfoCategoriesQualifyExterList]
    ] = Field(None, description="资质条件分组")


class GetWxaStoreCateListDataAllCategoryInfoCategories(BaseResponse):
    """类目条目.

    Attributes:
        id: 类目id。
        level: 类目的级别，一级或者二级类目。
        sensitive_type: 0或者1， 0表示不用特殊处理 1表示创建该类目的门店小程序时，需要添加相关证件。
        name: 类目名称。
        children: 子节点。
        father: 父节点。
        qualify: 类目资质要求。
        scene: 业务场景。
    """

    id: Optional[int] = Field(None, description="类目id")
    level: Optional[JSONNumber] = Field(
        None, description="类目的级别，一级或者二级类目"
    )
    sensitive_type: Optional[int] = Field(
        None,
        description="0或者1， 0表示不用特殊处理 1表示创建该类目的门店小程序时，需要添加相关证件",
    )
    name: Optional[str] = Field(None, description="类目名称")
    children: Optional[list[int]] = Field(None, description="子节点")
    father: Optional[int] = Field(None, description="父节点")
    qualify: Optional[GetWxaStoreCateListDataAllCategoryInfoCategoriesQualify] = Field(
        None, description="类目资质要求"
    )
    scene: Optional[int] = Field(None, description="业务场景")


class GetWxaStoreCateListDataAllCategoryInfo(BaseResponse):
    """类目信息.

    Attributes:
        categories: 类目列表。
    """

    categories: Optional[list[GetWxaStoreCateListDataAllCategoryInfoCategories]] = (
        Field(None, description="类目列表")
    )


class GetWxaStoreCateListData(BaseResponse):
    """数据.

    Attributes:
        all_category_info: 类目信息。
    """

    all_category_info: Optional[GetWxaStoreCateListDataAllCategoryInfo] = Field(
        None, description="类目信息"
    )


class GetWxaStoreCateListResponse(BaseResponse):
    """查询门店小程序可选类目及相应资质要求的响应数据.

    Attributes:
        data: 数据。
    """

    data: Optional[GetWxaStoreCateListData] = Field(None, description="数据")


class NewGetPoiBusinessBaseInfoPhotoList(BaseResponse):
    """照片条目.

    Attributes:
        photo_url: 图片url。
    """

    photo_url: Optional[str] = Field(None, description="图片url")


class NewGetPoiBusinessBaseInfo(BaseResponse):
    """基本信息.

    Attributes:
        business_name: 商户名称。
        address: 地址。
        telephone: 联系电话。
        city: 城市。
        province: 省份。
        longitude: 经度。
        latitude: 纬度。
        photo_list: 照片列表。
        open_time: 开通时间。
        poi_id: 门店标识。
        status: 处理状态。
        district: 区县。
        qualification_num: 资质编号。
        qualification_name: 资质名称。
    """

    business_name: Optional[str] = Field(None, description="商户名称")
    address: Optional[str] = Field(None, description="地址")
    telephone: Optional[str] = Field(None, description="联系电话")
    city: Optional[str] = Field(None, description="城市")
    province: Optional[str] = Field(None, description="省份")
    longitude: Optional[float] = Field(None, ge=-180, le=180, description="经度")
    latitude: Optional[float] = Field(None, ge=-90, le=90, description="纬度")
    photo_list: Optional[list[NewGetPoiBusinessBaseInfoPhotoList]] = Field(
        None, description="照片列表"
    )
    open_time: Optional[str] = Field(None, description="开通时间")
    poi_id: Optional[str] = Field(None, description="门店标识")
    status: Optional[int] = Field(None, description="处理状态")
    district: Optional[str] = Field(None, description="区县")
    qualification_num: Optional[str] = Field(None, description="资质编号")
    qualification_name: Optional[str] = Field(None, description="资质名称")


class NewGetPoiBusiness(BaseResponse):
    """商户信息.

    Attributes:
        base_info: 基本信息。
    """

    base_info: Optional[NewGetPoiBusinessBaseInfo] = Field(None, description="基本信息")


class NewGetPoiResponse(BaseResponse):
    """查询门店小程序中指定门店的详细信息的响应数据.

    Attributes:
        business: 商户信息。
    """

    business: Optional[NewGetPoiBusiness] = Field(None, description="商户信息")


class NewGetPoiListBusinessListBaseInfo(BaseResponse):
    """基本信息.

    Attributes:
        business_name: 商户名称。
        address: 地址。
        telephone: 联系电话。
        categories: 类目列表。
        city: 城市。
        province: 省份。
        longitude: 经度。
        latitude: 纬度。
        photo_list: 照片列表。
        open_time: 开通时间。
        poi_id: 门店标识。
        status: 处理状态。
        district: 区县。
        qualification_list: 资质列表。
        qualification_num: 资质编号。
        qualification_name: 资质名称。
    """

    business_name: Optional[str] = Field(None, description="商户名称")
    address: Optional[str] = Field(None, description="地址")
    telephone: Optional[str] = Field(None, description="联系电话")
    categories: Optional[list[JSONValue]] = Field(None, description="类目列表")
    city: Optional[str] = Field(None, description="城市")
    province: Optional[str] = Field(None, description="省份")
    longitude: Optional[float] = Field(None, ge=-180, le=180, description="经度")
    latitude: Optional[float] = Field(None, ge=-90, le=90, description="纬度")
    photo_list: Optional[list[NewGetPoiBusinessBaseInfoPhotoList]] = Field(
        None, description="照片列表"
    )
    open_time: Optional[str] = Field(None, description="开通时间")
    poi_id: Optional[str] = Field(None, description="门店标识")
    status: Optional[int] = Field(None, description="处理状态")
    district: Optional[str] = Field(None, description="区县")
    qualification_list: Optional[list[JSONValue]] = Field(None, description="资质列表")
    qualification_num: Optional[str] = Field(None, description="资质编号")
    qualification_name: Optional[str] = Field(None, description="资质名称")


class NewGetPoiListBusinessList(BaseResponse):
    """门店条目.

    Attributes:
        poi_id: 门店id。
        business_name: 门店名称。
        longitude: 经度。
        latitude: 纬度。
        province: 省份。
        city: 城市。
        district: 区。
        address: 详细地址。
        telephone: 电话，可多个，使用英文分号间隔 010-6666666-111; 010-6666666; 010- 6666666-222。
        photo_list: 门店图片列表。
        qualification_name: 营业执照的名称。
        qualification_num: 营业执照号。
        open_time: 门店开放时间。
        status: 审核结果，1-审核通过，2-审核中，3-审核失败。
        base_info: 基本信息。
    """

    poi_id: Optional[str] = Field(None, description="门店id")
    business_name: Optional[str] = Field(None, description="门店名称")
    longitude: Optional[str] = Field(None, description="经度")
    latitude: Optional[str] = Field(None, description="纬度")
    province: Optional[str] = Field(None, description="省份")
    city: Optional[str] = Field(None, description="城市")
    district: Optional[str] = Field(None, description="区")
    address: Optional[str] = Field(None, description="详细地址")
    telephone: Optional[str] = Field(
        None,
        description="电话，可多个，使用英文分号间隔 010-6666666-111; 010-6666666; 010- 6666666-222",
    )
    photo_list: Optional[list[NewGetPoiBusinessBaseInfoPhotoList]] = Field(
        None, description="门店图片列表"
    )
    qualification_name: Optional[str] = Field(None, description="营业执照的名称")
    qualification_num: Optional[str] = Field(None, description="营业执照号")
    open_time: Optional[str] = Field(None, description="门店开放时间")
    status: Optional[int] = Field(
        None, description="审核结果，1-审核通过，2-审核中，3-审核失败"
    )
    base_info: Optional[NewGetPoiListBusinessListBaseInfo] = Field(
        None, description="基本信息"
    )


class NewGetPoiListResponse(BaseResponse):
    """分页查询门店小程序中的门店列表的响应数据.

    Attributes:
        business_list: 门店列表。
        total_count: 门店总数。
    """

    business_list: Optional[list[NewGetPoiListBusinessList]] = Field(
        None, description="门店列表"
    )
    total_count: Optional[int] = Field(None, description="门店总数")


class NewUpdatePoiData(BaseResponse):
    """更新信息.

    Attributes:
        has_audit_id: 是否需要审核(1表示需要，0表示不需要)。
        audit_id: 审核单id。
    """

    has_audit_id: Optional[int] = Field(
        None, description="是否需要审核(1表示需要，0表示不需要)"
    )
    audit_id: Optional[int] = Field(None, description="审核单id")


class NewUpdatePoiResponse(BaseResponse):
    """更新门店小程序中指定门店的资料的响应数据.

    Attributes:
        data: 更新信息。
    """

    data: Optional[NewUpdatePoiData] = Field(None, description="更新信息")


class PoiListSearchDataItem(BaseResponse):
    """信息数组条目.

    Attributes:
        branch_name: 门店名称。
        address: 地址描述。
        longitude: 经度。
        latitude: 纬度。
        telephone: 电话号码。
        category: 类目。
        soso_map_poi_uid: 地图点位id。协议字段为 sosomap_poi_uid。
        data_supply: 地图数据。
        pic_urls: 门店图片列表。
        card_id_list: 门店相应卡券列表。
    """

    branch_name: Optional[str] = Field(None, description="门店名称")
    address: Optional[str] = Field(None, description="地址描述")
    longitude: Optional[JSONNumber] = Field(None, ge=-180, le=180, description="经度")
    latitude: Optional[JSONNumber] = Field(None, ge=-90, le=90, description="纬度")
    telephone: Optional[str] = Field(None, description="电话号码")
    category: Optional[str] = Field(None, description="类目")
    soso_map_poi_uid: Optional[str] = Field(
        None, alias="sosomap_poi_uid", description="地图点位id"
    )
    data_supply: Optional[JSONNumber] = Field(None, description="地图数据")
    pic_urls: Optional[list[JSONValue]] = Field(None, description="门店图片列表")
    card_id_list: Optional[list[JSONValue]] = Field(
        None, description="门店相应卡券列表"
    )


class PoiListSearchData(BaseResponse):
    """地图信息.

    Attributes:
        item: 信息数组。
    """

    item: Optional[list[PoiListSearchDataItem]] = Field(None, description="信息数组")


class PoiListSearchResponse(BaseResponse):
    """搜索地图上的门店地点信息的响应数据.

    Attributes:
        data: 地图信息。
    """

    data: Optional[PoiListSearchData] = Field(None, description="地图信息")


class AddEntityShopRequest(BaseRequest):
    """将实体门店添加到门店小程序的请求参数.

    Attributes:
        map_poi_id: 从腾讯地图换取的位置点id， 即search_map_poi接口返回的sosomap_poi_uid字段。
        pic_list: 门店图片，可传多张图片，字段是一个 json 字符串。
        contract_phone: 联系电话。
        hour: 营业时间，格式11:11-12:12。
        credential: 经营资质证件号。
        company_name: 主体名字，如果复用公众号主体，则company_name为空，如果不复用公众号主体，则company_name为具体的主体名字。
        card_id: 卡券id，如果不需要添加卡券，该参数可为空 目前仅开放支持会员卡、买单和刷卡支付券，不支持自定义code，需要先去公众平台卡券后台创建cardid。
        qualification_list: 相关证明材料 临时素材mediaid 不复用公众号主体时，才需要填 支持0~5个mediaid，例如mediaid1 或 mediaid2。
        poi_id: 如果是从门店管理迁移门店到门店小程序，则需要填该字段。
    """

    map_poi_id: str = Field(
        description="从腾讯地图换取的位置点id， 即search_map_poi接口返回的sosomap_poi_uid字段。"
    )
    pic_list: str = Field(
        description="门店图片，可传多张图片，字段是一个 json 字符串。"
    )
    contract_phone: str = Field(description="联系电话。")
    hour: Optional[str] = Field(None, description="营业时间，格式11:11-12:12。")
    credential: str = Field(description="经营资质证件号。")
    company_name: Optional[str] = Field(
        None,
        description="主体名字，如果复用公众号主体，则company_name为空，如果不复用公众号主体，则company_name为具体的主体名字。",
    )
    card_id: Optional[str] = Field(
        None,
        description="卡券id，如果不需要添加卡券，该参数可为空 目前仅开放支持会员卡、买单和刷卡支付券，不支持自定义code，需要先去公众平台卡券后台创建cardid。",
    )
    qualification_list: Optional[
        Union[Annotated[List[str], Field(max_length=5)], str]
    ] = Field(
        None,
        description="相关证明材料 临时素材mediaid 不复用公众号主体时，才需要填 支持0~5个mediaid，例如mediaid1 或 mediaid2。",
    )
    poi_id: Optional[str] = Field(
        None, description="如果是从门店管理迁移门店到门店小程序，则需要填该字段。"
    )


class ApplyWxaStoreRequest(BaseRequest):
    """提交主体资料以申请创建门店小程序的请求参数.

    Attributes:
        first_cat_id: 一级类目id。协议字段为 first_catid。
        second_cat_id: 二级类目id。协议字段为 second_catid。
        head_img_media_id: 头像临时素材mediaid( 支持jpg和png格式的图片)。协议字段为 headimg_mediaid。
        nickname: 门店小程序的昵称 名称长度为4-30个字符（中文算两个字符）。
        intro: 门店小程序的介绍。
        qualification_list: 类目相关证件，临时素材mediaid。
        org_code: 营业执照或组织代码证，临时素材mediaid。
        other_files: 补充材料，临时素材mediaid。
    """

    first_cat_id: int = Field(alias="first_catid", description="一级类目id。")
    second_cat_id: int = Field(alias="second_catid", description="二级类目id。")
    head_img_media_id: str = Field(
        alias="headimg_mediaid",
        validation_alias=AliasChoices("headimg_mediaid", "headimg_media_id"),
        description="头像临时素材mediaid( 支持jpg和png格式的图片)。",
    )
    nickname: Annotated[str, text_width(4, 30)] = Field(
        description="门店小程序的昵称 名称长度为4-30个字符（中文算两个字符）。"
    )
    intro: str = Field(description="门店小程序的介绍。")
    qualification_list: str = Field(description="类目相关证件，临时素材mediaid。")
    org_code: Optional[str] = Field(
        None, description="营业执照或组织代码证，临时素材mediaid。"
    )
    other_files: Optional[str] = Field(None, description="补充材料，临时素材mediaid。")


class CreateNewPoiIdRequest(BaseRequest):
    """在腾讯地图中创建门店地点的请求参数.

    Attributes:
        name: 名字。
        longitude: 经度。
        latitude: 纬度。
        province: 省份。
        city: 城市。
        district: 区。
        address: 详细地址。
        category: 类目，比如美食:中餐厅。
        telephone: 电话，可多个，使用英文分号间隔 010-6666666-111; 010-6666666; 010- 6666666-222。
        photo: 门店图片url。
        license: 营业执照url。
        introduct: 介绍。
        district_id: 腾讯地图拉取省市区信息接口返回的id。协议字段为 districtid。
        poi_id: 如果是迁移门店， 必须填 poi_id字段。
    """

    name: str = Field(description="名字。")
    longitude: str = Field(description="经度。")
    latitude: str = Field(description="纬度。")
    province: str = Field(description="省份。")
    city: str = Field(description="城市。")
    district: str = Field(description="区。")
    address: str = Field(description="详细地址。")
    category: str = Field(description="类目，比如美食:中餐厅。")
    telephone: str = Field(
        description="电话，可多个，使用英文分号间隔 010-6666666-111; 010-6666666; 010- 6666666-222。"
    )
    photo: str = Field(description="门店图片url。")
    license: str = Field(description="营业执照url。")
    introduct: str = Field(description="介绍。")
    district_id: str = Field(
        alias="districtid", description="腾讯地图拉取省市区信息接口返回的id。"
    )
    poi_id: str = Field(description="如果是迁移门店， 必须填 poi_id字段。")


class GetWxaStoreAuditInfoRequest(BaseRequest):
    """查询门店小程序的审核结果的请求参数.

    Attributes:
        audit_id: 审核单id。
    """

    audit_id: int = Field(description="审核单id。")


class ModifyWxaStoreRequest(BaseRequest):
    """修改门店小程序的头像或简介的请求参数.

    Attributes:
        head_img_media_id: 门店头像的临时素材mediaid，不改可传空值。协议字段为 headimg_mediaid。
        intro: 门店小程序的介绍，不改可传空值。
    """

    head_img_media_id: str = Field(
        alias="headimg_mediaid",
        validation_alias=AliasChoices("headimg_mediaid", "headimg_media_id"),
        description="门店头像的临时素材mediaid，不改可传空值。",
    )
    intro: str = Field(description="门店小程序的介绍，不改可传空值。")


class NewDelPoiRequest(BaseRequest):
    """删除门店小程序中的指定门店的请求参数.

    Attributes:
        poi_id: 为门店小程序添加门店，审核成功后返回的门店id。
    """

    poi_id: str = Field(description="为门店小程序添加门店，审核成功后返回的门店id。")


class NewGetPoiRequest(BaseRequest):
    """查询门店小程序中指定门店的详细信息的请求参数.

    Attributes:
        poi_id: 为门店小程序添加门店，审核成功后返回的门店id。
    """

    poi_id: str = Field(description="为门店小程序添加门店，审核成功后返回的门店id。")


class NewGetPoiListRequest(BaseRequest):
    """分页查询门店小程序中的门店列表的请求参数.

    Attributes:
        offset: 获取门店列表的初始偏移位置，从0开始计数。
        limit: 获取门店个数。
    """

    offset: int = Field(ge=0, description="获取门店列表的初始偏移位置，从0开始计数。")
    limit: int = Field(description="获取门店个数。")


class NewUpdatePoiRequest(BaseRequest):
    """更新门店小程序中指定门店的资料的请求参数.

    Attributes:
        poi_id: 为门店小程序添加门店，审核成功后返回的门店id。
        pic_list: 门店图片，可传多张图片，字段是一个 json 字符串。
        contract_phone: 联系电话。
        hour: 营业时间，格式11:11-12:12。
        card_id: 卡券id，如果不需要添加卡券，该参数可为空 目前仅开放支持会员卡、买单和刷卡支付券，不支持自定义code，需要先去公众平台卡券后台创建cardid。
        map_poi_id: 地图地点标识。
    """

    poi_id: str = Field(description="为门店小程序添加门店，审核成功后返回的门店id。")
    pic_list: str = Field(
        description="门店图片，可传多张图片，字段是一个 json 字符串。"
    )
    contract_phone: str = Field(description="联系电话。")
    hour: str = Field(description="营业时间，格式11:11-12:12。")
    card_id: Optional[str] = Field(
        None,
        description="卡券id，如果不需要添加卡券，该参数可为空 目前仅开放支持会员卡、买单和刷卡支付券，不支持自定义code，需要先去公众平台卡券后台创建cardid。",
    )
    map_poi_id: Optional[str] = Field(None, description="地图地点标识。")


class PoiListSearchRequest(BaseRequest):
    """搜索地图上的门店地点信息的请求参数.

    Attributes:
        district_id: 对应 拉取省市区信息接口 中的id字段。协议字段为 districtid。
        keyword: 搜索的关键词。
    """

    district_id: int = Field(
        alias="districtid", description="对应 拉取省市区信息接口 中的id字段。"
    )
    keyword: str = Field(description="搜索的关键词。")
