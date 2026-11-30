"""微信公众号 stores/miniapp 接口。"""

from typing import Optional, Union

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.official_account.models.stores.miniapp import (
    AddEntityShopRequest,
    AddEntityShopResponse,
    ApplywxastoreRequest,
    CreateNewpoidRequest,
    CreateNewpoidResponse,
    GetDistrictListResponse,
    GetWxaStoreAuditInfoRequest,
    GetWxaStoreAuditInfoResponse,
    GetWxastorecatelistResponse,
    ModifywxastoreRequest,
    NewdelpoiRequest,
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

from ...base_api import OfficialAccountAPI


class MiniAppAPI(OfficialAccountAPI):
    @validate_request
    def addentityshop(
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
    ) -> AccountResponse[AddEntityShopResponse]:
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
        :returns: AddEntityShopResponse 对象，业务结果位于 data，其中的字段有 audit_id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AddEntityShopResponse]

        适用账号：公众号（可调用）、服务号（可调用）。
        qualification_list 按参数表可传数组，官方示例对单项材料使用字符串。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_addentityshop.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_addentityshop.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_addentityshop.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_addentityshop.md
        """
        return self._request(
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
            result_processor=account_response_parser(AddEntityShopResponse),
        )

    @validate_request
    def applywxastore(
        self,
        first_catid: int,
        second_catid: int,
        headimg_mediaid: str,
        nickname: str,
        intro: str,
        qualification_list: str,
        *,
        org_code: Optional[str] = None,
        other_files: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：applywxastore

        该接口用于提交主体资料以申请创建门店小程序。

        :param first_catid: 一级类目id。
        :type first_catid: int
        :param second_catid: 二级类目id。
        :type second_catid: int
        :param headimg_mediaid: 头像临时素材mediaid( 支持jpg和png格式的图片)。
        :type headimg_mediaid: str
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
        return self._request(
            "POST",
            "/wxa/apply_merchant",
            json=ApplywxastoreRequest(
                first_catid=first_catid,
                second_catid=second_catid,
                headimg_mediaid=headimg_mediaid,
                nickname=nickname,
                intro=intro,
                qualification_list=qualification_list,
                org_code=org_code,
                other_files=other_files,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def createnewpoid(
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
        license: str,
        introduct: str,
        districtid: str,
        poi_id: str,
    ) -> AccountResponse[CreateNewpoidResponse]:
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
        :param license: 营业执照url。
        :type license: str
        :param introduct: 介绍。
        :type introduct: str
        :param districtid: 腾讯地图拉取省市区信息接口返回的id。
        :type districtid: str
        :param poi_id: 如果是迁移门店， 必须填 poi_id字段。
        :type poi_id: str
        :returns: CreateNewpoidResponse 对象，业务结果位于 data，其中的字段有 base_id、rich_id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CreateNewpoidResponse]

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_createnewpoid.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_createnewpoid.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_createnewpoid.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_createnewpoid.md
        """
        return self._request(
            "POST",
            "/wxa/create_map_poi",
            json=CreateNewpoidRequest(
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
                license=license,
                introduct=introduct,
                districtid=districtid,
                poi_id=poi_id,
            ).to_payload(),
            result_processor=account_response_parser(CreateNewpoidResponse),
        )

    @validate_request
    def getdistrictlist(self) -> AccountResponse[GetDistrictListResponse]:
        """接口英文名：getdistrictlist

        该接口用于查询门店地址所需的省、市、区信息。

        :returns: GetDistrictListResponse 对象，包含 status、message、data_version、result。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetDistrictListResponse]

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_getdistrictlist.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_getdistrictlist.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_getdistrictlist.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_getdistrictlist.md
        """
        return self._request(
            "GET",
            "/wxa/get_district",
            result_processor=account_response_parser(GetDistrictListResponse),
        )

    @validate_request
    def getwxastoreauditinfo(
        self, *, audit_id: Optional[int] = None
    ) -> AccountResponse[GetWxaStoreAuditInfoResponse]:
        """接口英文名：getwxastoreauditinfo

        该接口用于查询门店小程序的审核结果。

        :param audit_id: 审核单id。
        :type audit_id: Optional[int]
        :returns: GetWxaStoreAuditInfoResponse 对象，业务结果位于 data，其中的字段有 audit_id、status、reason。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetWxaStoreAuditInfoResponse]

        适用账号：公众号（可调用）、服务号（可调用）。
        官方 GET 示例省略审核单 ID。如显式指定 audit_id，按参数表放入 JSON 请求体。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_getwxastoreauditinfo.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_getwxastoreauditinfo.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_getwxastoreauditinfo.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_getwxastoreauditinfo.md
        """
        return self._request(
            "GET",
            "/wxa/get_merchant_audit_info",
            json=GetWxaStoreAuditInfoRequest(audit_id=audit_id).to_payload()
            if audit_id is not None
            else None,
            result_processor=account_response_parser(GetWxaStoreAuditInfoResponse),
        )

    @validate_request
    def getwxastorecatelist(self) -> AccountResponse[GetWxastorecatelistResponse]:
        """接口英文名：getwxastorecatelist

        该接口用于查询门店小程序可选类目及相应资质要求。

        :returns: GetWxastorecatelistResponse 对象，业务结果位于 data，其中的字段有 all_category_info。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetWxastorecatelistResponse]

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_getwxastorecatelist.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_getwxastorecatelist.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_getwxastorecatelist.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_getwxastorecatelist.md
        """
        return self._request(
            "GET",
            "/wxa/get_merchant_category",
            result_processor=account_response_parser(GetWxastorecatelistResponse),
        )

    @validate_request
    def modifywxastore(self, headimg_mediaid: str, intro: str) -> StatusResponse:
        """接口英文名：modifywxastore

        该接口用于修改门店小程序的头像或简介。

        :param headimg_mediaid: 门店头像的临时素材mediaid，不改可传空值。
        :type headimg_mediaid: str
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
        return self._request(
            "POST",
            "/wxa/modify_merchant",
            json=ModifywxastoreRequest(
                headimg_mediaid=headimg_mediaid, intro=intro
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def newdelpoi(self, poi_id: str) -> StatusResponse:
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
        return self._request(
            "POST",
            "/wxa/del_store",
            json=NewdelpoiRequest(poi_id=poi_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def newgetpoi(self, poi_id: str) -> AccountResponse[NewGetPoiResponse]:
        """接口英文名：newgetpoi

        该接口用于查询门店小程序中指定门店的详细信息。

        :param poi_id: 为门店小程序添加门店，审核成功后返回的门店id。
        :type poi_id: str
        :returns: NewGetPoiResponse 对象，business.base_info 包含门店名称、地址等基本信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[NewGetPoiResponse]

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_newgetpoi.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_newgetpoi.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_newgetpoi.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_newgetpoi.md
        """
        return self._request(
            "POST",
            "/wxa/get_store_info",
            json=NewGetPoiRequest(poi_id=poi_id).to_payload(),
            result_processor=account_response_parser(NewGetPoiResponse),
        )

    @validate_request
    def newgetpoilist(
        self, offset: int, limit: int
    ) -> AccountResponse[NewGetPoiListResponse]:
        """接口英文名：newgetpoilist

        该接口用于分页查询门店小程序中的门店列表。

        :param offset: 获取门店列表的初始偏移位置，从0开始计数。
        :type offset: int
        :param limit: 获取门店个数。
        :type limit: int
        :returns: NewGetPoiListResponse 对象，包含 business_list、total_count。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[NewGetPoiListResponse]

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_newgetpoilist.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_newgetpoilist.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_newgetpoilist.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_newgetpoilist.md
        """
        return self._request(
            "POST",
            "/wxa/get_store_list",
            json=NewGetPoiListRequest(offset=offset, limit=limit).to_payload(),
            result_processor=account_response_parser(NewGetPoiListResponse),
        )

    @validate_request
    def newupdatepoi(
        self,
        poi_id: str,
        pic_list: str,
        contract_phone: str,
        hour: str,
        *,
        card_id: Optional[str] = None,
        map_poi_id: Optional[str] = None,
    ) -> AccountResponse[NewUpdatePoiResponse]:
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
        :returns: NewUpdatePoiResponse 对象，业务结果位于 data，其中的字段有 has_audit_id、audit_id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[NewUpdatePoiResponse]

        适用账号：公众号（可调用）、服务号（可调用）。
        map_poi_id 来自官方示例，卡券信息可省略。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_newupdatepoi.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_newupdatepoi.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_newupdatepoi.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_newupdatepoi.md
        """
        return self._request(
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
            result_processor=account_response_parser(NewUpdatePoiResponse),
        )

    @validate_request
    def poilistsearch(
        self, districtid: int, keyword: str
    ) -> AccountResponse[PoiListSearchResponse]:
        """接口英文名：poilistsearch

        该接口用于搜索地图上的门店地点信息。

        :param districtid: 对应 拉取省市区信息接口 中的id字段。
        :type districtid: int
        :param keyword: 搜索的关键词。
        :type keyword: str
        :returns: PoiListSearchResponse 对象，业务结果位于 data，其中的字段有 item。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[PoiListSearchResponse]

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_poilistsearch.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_poilistsearch.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_poilistsearch.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/stores/miniapp/api_poilistsearch.md
        """
        return self._request(
            "POST",
            "/wxa/search_map_poi",
            json=PoiListSearchRequest(
                districtid=districtid, keyword=keyword
            ).to_payload(),
            result_processor=account_response_parser(PoiListSearchResponse),
        )
