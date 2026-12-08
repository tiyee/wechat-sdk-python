# Generated from src/official_account/api/stores/mini_app.py by tools/generate_aio_api.py.
"""微信公众号 stores/mini_app 接口。"""

from typing import Optional, Union

from ....core.request import renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.stores.mini_app import (
    AddEntityShopRequest,
    AddEntityShopResponse,
    ApplyWxaStoreRequest,
    CreateNewPoiIdRequest,
    CreateNewPoiIdResponse,
    GetDistrictListResponse,
    GetWxaStoreAuditInfoRequest,
    GetWxaStoreAuditInfoResponse,
    GetWxaStoreCateListResponse,
    ModifyWxaStoreRequest,
    NewDelPoiRequest,
    NewGetPoiListRequest,
    NewGetPoiListResponse,
    NewGetPoiRequest,
    NewGetPoiResponse,
    NewUpdatePoiRequest,
    NewUpdatePoiResponse,
    PoiListSearchRequest,
    PoiListSearchResponse,
    StatusResponse,
)
from .._base import OfficialAccountAPI


class MiniAppAPI(OfficialAccountAPI):
    @validate_request
    async def add_entity_shop(
        self,
        map_poi_id: str,
        pic_list: str,
        contract_phone: str,
        credential: str,
        *,
        hour: Optional[str] = None,
        company_name: Optional[str] = None,
        card_id: Optional[str] = None,
        qualification_list: Optional[Union[list[str], str]] = None,
        poi_id: Optional[str] = None,
    ) -> AddEntityShopResponse:
        """接口英文名：addentityshop

        该接口用于将实体门店添加到门店小程序。

        :param map_poi_id: 从腾讯地图换取的位置点id， 即search_map_poi接口返回的sosomap_poi_uid字段。
        :type map_poi_id: str
        :param pic_list: 门店图片，可传多张图片，字段是一个 json 字符串。
        :type pic_list: str
        :param contract_phone: 联系电话。
        :type contract_phone: str
        :param credential: 经营资质证件号。
        :type credential: str
        :param hour: 营业时间，格式11:11-12:12。
        :type hour: Optional[str]
        :param company_name: 主体名字，如果复用公众号主体，则company_name为空，如果不复用公众号主体，则company_name为具体的主体名字。
        :type company_name: Optional[str]
        :param card_id: 卡券id，如果不需要添加卡券，该参数可为空 目前仅开放支持会员卡、买单和刷卡支付券，不支持自定义code，需要先去公众平台卡券后台创建cardid。
        :type card_id: Optional[str]
        :param qualification_list: 相关证明材料 临时素材mediaid 不复用公众号主体时，才需要填 支持0~5个mediaid，例如mediaid1 或 mediaid2。
        :type qualification_list: Optional[Union[list[str], str]]
        :param poi_id: 如果是从门店管理迁移门店到门店小程序，则需要填该字段。
        :type poi_id: Optional[str]
        :returns: AddEntityShopResponse 对象，业务结果位于 data，其中的字段有 audit_id。
        :rtype: AddEntityShopResponse

        适用账号：公众号（可调用）、服务号（可调用）。
        qualification_list 按参数表可传数组，官方示例对单项材料使用字符串。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_addentityshop.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_addentityshop.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_addentityshop.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_addentityshop.md
        """
        return await self._arequest(
            "POST",
            "/wxa/add_store",
            json=AddEntityShopRequest(
                map_poi_id=map_poi_id,
                pic_list=pic_list,
                contract_phone=contract_phone,
                hour=hour,
                credential=credential,
                company_name=company_name,
                card_id=card_id,
                qualification_list=qualification_list,
                poi_id=poi_id,
            ).to_payload(),
            result_processor=response_parser(AddEntityShopResponse),
        )

    @renamed_keywords(
        first_catid="first_cat_id",
        second_catid="second_cat_id",
        headimg_mediaid="head_img_media_id",
    )
    @validate_request
    async def apply_wxa_store(
        self,
        first_cat_id: int,
        second_cat_id: int,
        head_img_media_id: str,
        nickname: str,
        intro: str,
        qualification_list: str,
        *,
        org_code: Optional[str] = None,
        other_files: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：applywxastore

        该接口用于提交主体资料以申请创建门店小程序。

        :param first_cat_id: 一级类目id。
        :type first_cat_id: int
        :param second_cat_id: 二级类目id。
        :type second_cat_id: int
        :param head_img_media_id: 头像临时素材mediaid( 支持jpg和png格式的图片)。
        :type head_img_media_id: str
        :param nickname: 门店小程序的昵称 名称长度为4-30个字符（中文算两个字符）。
        :type nickname: str
        :param intro: 门店小程序的介绍。
        :type intro: str
        :param qualification_list: 类目相关证件，临时素材mediaid。
        :type qualification_list: str
        :param org_code: 营业执照或组织代码证，临时素材mediaid。
        :type org_code: Optional[str]
        :param other_files: 补充材料，临时素材mediaid。
        :type other_files: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_applywxastore.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_applywxastore.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_applywxastore.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_applywxastore.md
        """
        return await self._arequest(
            "POST",
            "/wxa/apply_merchant",
            json=ApplyWxaStoreRequest(
                first_catid=first_cat_id,
                second_catid=second_cat_id,
                headimg_mediaid=head_img_media_id,
                nickname=nickname,
                intro=intro,
                qualification_list=qualification_list,
                org_code=org_code,
                other_files=other_files,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(license="business_license_url", districtid="district_id")
    @validate_request
    async def create_new_poi_id(
        self,
        name: str,
        longitude: str,
        latitude: str,
        province: str,
        city: str,
        district: str,
        address: str,
        category: str,
        telephone: str,
        photo: str,
        business_license_url: str,
        introduct: str,
        district_id: str,
        poi_id: str,
    ) -> CreateNewPoiIdResponse:
        """接口英文名：createnewpoid

        该接口用于在腾讯地图中创建门店地点。

        :param name: 名字。
        :type name: str
        :param longitude: 经度。
        :type longitude: str
        :param latitude: 纬度。
        :type latitude: str
        :param province: 省份。
        :type province: str
        :param city: 城市。
        :type city: str
        :param district: 区。
        :type district: str
        :param address: 详细地址。
        :type address: str
        :param category: 类目，比如美食:中餐厅。
        :type category: str
        :param telephone: 电话，可多个，使用英文分号间隔 010-6666666-111; 010-6666666; 010- 6666666-222。
        :type telephone: str
        :param photo: 门店图片url。
        :type photo: str
        :param business_license_url: 营业执照url。
        :type business_license_url: str
        :param introduct: 介绍。
        :type introduct: str
        :param district_id: 腾讯地图拉取省市区信息接口返回的id。
        :type district_id: str
        :param poi_id: 如果是迁移门店， 必须填 poi_id字段。
        :type poi_id: str
        :returns: CreateNewPoiIdResponse 对象，业务结果位于 data，其中的字段有 base_id、rich_id。
        :rtype: CreateNewPoiIdResponse

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_createnewpoid.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_createnewpoid.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_createnewpoid.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_createnewpoid.md
        """
        return await self._arequest(
            "POST",
            "/wxa/create_map_poi",
            json=CreateNewPoiIdRequest(
                name=name,
                longitude=longitude,
                latitude=latitude,
                province=province,
                city=city,
                district=district,
                address=address,
                category=category,
                telephone=telephone,
                photo=photo,
                license=business_license_url,
                introduct=introduct,
                districtid=district_id,
                poi_id=poi_id,
            ).to_payload(),
            result_processor=response_parser(CreateNewPoiIdResponse),
        )

    @validate_request
    async def get_district_list(self) -> GetDistrictListResponse:
        """接口英文名：getdistrictlist

        该接口用于查询门店地址所需的省、市、区信息。

        :returns: GetDistrictListResponse 对象，包含 status、message、data_version、result。
        :rtype: GetDistrictListResponse

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_getdistrictlist.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_getdistrictlist.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_getdistrictlist.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_getdistrictlist.md
        """
        return await self._arequest(
            "GET",
            "/wxa/get_district",
            result_processor=response_parser(GetDistrictListResponse),
        )

    @validate_request
    async def get_wxa_store_audit_info(
        self, *, audit_id: Optional[int] = None
    ) -> GetWxaStoreAuditInfoResponse:
        """接口英文名：getwxastoreauditinfo

        该接口用于查询门店小程序的审核结果。

        :param audit_id: 审核单id。
        :type audit_id: Optional[int]
        :returns: GetWxaStoreAuditInfoResponse 对象，业务结果位于 data，其中的字段有 audit_id、status、reason。
        :rtype: GetWxaStoreAuditInfoResponse

        适用账号：公众号（可调用）、服务号（可调用）。
        官方 GET 示例省略审核单 ID。如显式指定 audit_id，按参数表放入 JSON 请求体。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_getwxastoreauditinfo.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_getwxastoreauditinfo.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_getwxastoreauditinfo.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_getwxastoreauditinfo.md
        """
        return await self._arequest(
            "GET",
            "/wxa/get_merchant_audit_info",
            json=GetWxaStoreAuditInfoRequest(audit_id=audit_id).to_payload()
            if audit_id is not None
            else None,
            result_processor=response_parser(GetWxaStoreAuditInfoResponse),
        )

    @validate_request
    async def get_wxa_store_cate_list(self) -> GetWxaStoreCateListResponse:
        """接口英文名：getwxastorecatelist

        该接口用于查询门店小程序可选类目及相应资质要求。

        :returns: GetWxaStoreCateListResponse 对象，业务结果位于 data，其中的字段有 all_category_info。
        :rtype: GetWxaStoreCateListResponse

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_getwxastorecatelist.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_getwxastorecatelist.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_getwxastorecatelist.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_getwxastorecatelist.md
        """
        return await self._arequest(
            "GET",
            "/wxa/get_merchant_category",
            result_processor=response_parser(GetWxaStoreCateListResponse),
        )

    @renamed_keywords(headimg_mediaid="head_img_media_id")
    @validate_request
    async def modify_wxa_store(
        self, head_img_media_id: str, intro: str
    ) -> StatusResponse:
        """接口英文名：modifywxastore

        该接口用于修改门店小程序的头像或简介。

        :param head_img_media_id: 门店头像的临时素材mediaid，不改可传空值。
        :type head_img_media_id: str
        :param intro: 门店小程序的介绍，不改可传空值。
        :type intro: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_modifywxastore.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_modifywxastore.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_modifywxastore.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_modifywxastore.md
        """
        return await self._arequest(
            "POST",
            "/wxa/modify_merchant",
            json=ModifyWxaStoreRequest(
                headimg_mediaid=head_img_media_id, intro=intro
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def new_del_poi(self, poi_id: str) -> StatusResponse:
        """接口英文名：newdelpoi

        该接口用于删除门店小程序中的指定门店。

        :param poi_id: 为门店小程序添加门店，审核成功后返回的门店id。
        :type poi_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_newdelpoi.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_newdelpoi.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_newdelpoi.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_newdelpoi.md
        """
        return await self._arequest(
            "POST",
            "/wxa/del_store",
            json=NewDelPoiRequest(poi_id=poi_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def new_get_poi(self, poi_id: str) -> NewGetPoiResponse:
        """接口英文名：newgetpoi

        该接口用于查询门店小程序中指定门店的详细信息。

        :param poi_id: 为门店小程序添加门店，审核成功后返回的门店id。
        :type poi_id: str
        :returns: NewGetPoiResponse 对象，business.base_info 包含门店名称、地址等基本信息。
        :rtype: NewGetPoiResponse

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_newgetpoi.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_newgetpoi.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_newgetpoi.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_newgetpoi.md
        """
        return await self._arequest(
            "POST",
            "/wxa/get_store_info",
            json=NewGetPoiRequest(poi_id=poi_id).to_payload(),
            result_processor=response_parser(NewGetPoiResponse),
        )

    @validate_request
    async def new_get_poi_list(self, offset: int, limit: int) -> NewGetPoiListResponse:
        """接口英文名：newgetpoilist

        该接口用于分页查询门店小程序中的门店列表。

        :param offset: 获取门店列表的初始偏移位置，从0开始计数。
        :type offset: int
        :param limit: 获取门店个数。
        :type limit: int
        :returns: NewGetPoiListResponse 对象，包含 business_list、total_count。
        :rtype: NewGetPoiListResponse

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_newgetpoilist.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_newgetpoilist.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_newgetpoilist.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_newgetpoilist.md
        """
        return await self._arequest(
            "POST",
            "/wxa/get_store_list",
            json=NewGetPoiListRequest(offset=offset, limit=limit).to_payload(),
            result_processor=response_parser(NewGetPoiListResponse),
        )

    @validate_request
    async def new_update_poi(
        self,
        poi_id: str,
        pic_list: str,
        contract_phone: str,
        hour: str,
        *,
        card_id: Optional[str] = None,
        map_poi_id: Optional[str] = None,
    ) -> NewUpdatePoiResponse:
        """接口英文名：newupdatepoi

        该接口用于更新门店小程序中指定门店的资料。

        :param poi_id: 为门店小程序添加门店，审核成功后返回的门店id。
        :type poi_id: str
        :param pic_list: 门店图片，可传多张图片，字段是一个 json 字符串。
        :type pic_list: str
        :param contract_phone: 联系电话。
        :type contract_phone: str
        :param hour: 营业时间，格式11:11-12:12。
        :type hour: str
        :param card_id: 卡券id，如果不需要添加卡券，该参数可为空 目前仅开放支持会员卡、买单和刷卡支付券，不支持自定义code，需要先去公众平台卡券后台创建cardid。
        :type card_id: Optional[str]
        :param map_poi_id: 地图地点标识。
        :type map_poi_id: Optional[str]
        :returns: NewUpdatePoiResponse 对象，业务结果位于 data，其中的字段有 has_audit_id、audit_id。
        :rtype: NewUpdatePoiResponse

        适用账号：公众号（可调用）、服务号（可调用）。
        map_poi_id 来自官方示例，卡券信息可省略。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_newupdatepoi.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_newupdatepoi.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_newupdatepoi.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_newupdatepoi.md
        """
        return await self._arequest(
            "POST",
            "/wxa/update_store",
            json=NewUpdatePoiRequest(
                poi_id=poi_id,
                pic_list=pic_list,
                contract_phone=contract_phone,
                hour=hour,
                card_id=card_id,
                map_poi_id=map_poi_id,
            ).to_payload(),
            result_processor=response_parser(NewUpdatePoiResponse),
        )

    @renamed_keywords(districtid="district_id")
    @validate_request
    async def poi_list_search(
        self, district_id: int, keyword: str
    ) -> PoiListSearchResponse:
        """接口英文名：poilistsearch

        该接口用于搜索地图上的门店地点信息。

        :param district_id: 对应 拉取省市区信息接口 中的id字段。
        :type district_id: int
        :param keyword: 搜索的关键词。
        :type keyword: str
        :returns: PoiListSearchResponse 对象，业务结果位于 data，其中的字段有 item。
        :rtype: PoiListSearchResponse

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_poilistsearch.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_poilistsearch.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_poilistsearch.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_poilistsearch.md
        """
        return await self._arequest(
            "POST",
            "/wxa/search_map_poi",
            json=PoiListSearchRequest(
                districtid=district_id, keyword=keyword
            ).to_payload(),
            result_processor=response_parser(PoiListSearchResponse),
        )
