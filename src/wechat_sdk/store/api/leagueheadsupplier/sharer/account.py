from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.leagueheadsupplier.sharer.account import (
    GetBindSharerListRequest,
    GetBindSharerListResponse,
    GetBindShopListRequest,
    GetBindShopListResponse,
    GetBindShopPromoterListRequest,
    GetBindShopPromoterListResponse,
    GetBindTalentListRequest,
    GetBindTalentListResponse,
    GetPromoterregisterandbindstatusRequest,
    GetPromoterregisterandbindstatusResponse,
    MmecpromoterHeadsupplierUnbindPromoterRequest,
    SetsharercommissioninfoRequest,
    StatusResponse,
)


class AccountAPI(StoreAPI):
    @validate_request
    def getpromoterregisterandbindstatus(
        self,
        *,
        is_simple_register: bool,
        sharer_openid: Optional[str] = None,
        sharer_appid: Optional[str] = None,
    ) -> AccountResponse[GetPromoterregisterandbindstatusResponse]:
        """接口英文名：getpromoterregisterandbindstatus

        该接口用于获取推客的注册状态以及和机构的绑定状态。

        :param is_simple_register: 是否简易注册。简易注册允许推客使用机构自行分佣；使用平台分佣时，推客须开通商户号作为收款账户。
        :type is_simple_register: bool
        :param sharer_openid: 推客在小程序中的 openid。
        :type sharer_openid: Optional[str]
        :param sharer_appid: 推客在微信电商平台注册的身份标识，和 sharer_openid 二选一。
        :type sharer_appid: Optional[str]
        :returns: GetPromoterregisterandbindstatusResponse 对象，包含 bind_status、register_status、register_business_type、register_query_string 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetPromoterregisterandbindstatusResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_getpromoterregisterandbindstatus.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/get_promoter_register_and_bind_status",
            json=GetPromoterregisterandbindstatusRequest(
                sharer_openid=sharer_openid,
                sharer_appid=sharer_appid,
                is_simple_register=is_simple_register,
            ).to_payload(),
            result_processor=account_response_parser(
                GetPromoterregisterandbindstatusResponse
            ),
        )

    @validate_request
    def setsharercommissioninfo(
        self, *, sharer_appid: str, commission_ratio: int, commission_type: int
    ) -> StatusResponse:
        """接口英文名：setsharercommissioninfo

        该接口用于设置推客的分佣类型和比例。

        :param sharer_appid: 推客在微信电商平台注册的身份标识。
        :type sharer_appid: str
        :param commission_ratio: 平台分佣时的分佣比例，范围为【100000 - 1000000】，代表【10%-100%】。
        :type commission_ratio: int
        :param commission_type: 分佣类型【 0：平台分佣， 1:机构自己分佣】。
        :type commission_type: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_setsharercommissioninfo.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/set_sharer_commission_info",
            json=SetsharercommissioninfoRequest(
                sharer_appid=sharer_appid,
                commission_ratio=commission_ratio,
                commission_type=commission_type,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getbindsharerlist(
        self,
        *,
        page_size: int,
        next_key: Optional[str] = None,
        sharer_appid: Optional[str] = None,
        sharer_openid: Optional[str] = None,
    ) -> AccountResponse[GetBindSharerListResponse]:
        """接口英文名：getbindsharerlist

        该接口用于获取机构绑定的推客信息。

        :param page_size: 一页获取多少个推客，最大 20。
        :type page_size: int
        :param next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        :type next_key: Optional[str]
        :param sharer_appid: 查询某个推客，传入推客的appid。
        :type sharer_appid: Optional[str]
        :param sharer_openid: 查询某个推客，传入推客的小程序openid。
        :type sharer_openid: Optional[str]
        :returns: GetBindSharerListResponse 对象，包含 sharer_info_list、next_key。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetBindSharerListResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_getbindsharerlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/get_bind_sharer_list",
            json=GetBindSharerListRequest(
                next_key=next_key,
                page_size=page_size,
                sharer_appid=sharer_appid,
                sharer_openid=sharer_openid,
            ).to_payload(),
            result_processor=account_response_parser(GetBindSharerListResponse),
        )

    @validate_request
    def mmecpromoter_headsupplier_unbind_promoter(
        self, *, sharer_appid: str
    ) -> StatusResponse:
        """接口英文名：mmecpromoter_headsupplier_unbind_promoter

        该接口用于机构解绑推客。

        :param sharer_appid: 推客的appid。
        :type sharer_appid: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_mmecpromoter_headsupplier_unbind_promoter.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/headsupplier_unbind_promoter",
            json=MmecpromoterHeadsupplierUnbindPromoterRequest(
                sharer_appid=sharer_appid
            ).to_payload(),
            inject_access_token=False,
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getbindshoplist(
        self, *, page_size: int, next_key: Optional[str] = None
    ) -> AccountResponse[GetBindShopListResponse]:
        """接口英文名：getbindshoplist

        该接口用于获取合作的小店列表。

        :param page_size: 一页获取多少个合作小店，最大 10。
        :type page_size: int
        :param next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        :type next_key: Optional[str]
        :returns: GetBindShopListResponse 对象，包含 next_key、shop_list、has_more。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetBindShopListResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_getbindshoplist.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/get_bind_shop_list",
            json=GetBindShopListRequest(
                next_key=next_key, page_size=page_size
            ).to_payload(),
            result_processor=account_response_parser(GetBindShopListResponse),
        )

    @validate_request
    def getbindshoppromoterlist(
        self, *, page_size: int, shop_appid: str, next_key: Optional[str] = None
    ) -> AccountResponse[GetBindShopPromoterListResponse]:
        """接口英文名：getbindshoppromoterlist

        该接口用于获取合作小店的关联账号列表。

        :param page_size: 一页获取多少个关联账号，最大 10。
        :type page_size: int
        :param shop_appid: 小店appid。
        :type shop_appid: str
        :param next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        :type next_key: Optional[str]
        :returns: GetBindShopPromoterListResponse 对象，包含 next_key、promoter_list、has_more。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetBindShopPromoterListResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_getbindshoppromoterlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/get_bind_shop_promoter_list",
            json=GetBindShopPromoterListRequest(
                next_key=next_key, page_size=page_size, shop_appid=shop_appid
            ).to_payload(),
            result_processor=account_response_parser(GetBindShopPromoterListResponse),
        )

    @validate_request
    def getbindtalentlist(
        self,
        *,
        page_size: int,
        next_key: Optional[str] = None,
        talent_appid: Optional[str] = None,
    ) -> AccountResponse[GetBindTalentListResponse]:
        """接口英文名：getbindtalentlist

        该接口用于获取合作的带货者列表。

        :param page_size: 一页获取多少个合作带货者，最大 10。
        :type page_size: int
        :param next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        :type next_key: Optional[str]
        :param talent_appid: 查询某个合作的带货者 appid。
        :type talent_appid: Optional[str]
        :returns: GetBindTalentListResponse 对象，包含 next_key、talent_list、has_more。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetBindTalentListResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_getbindtalentlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/get_bind_talent_list",
            json=GetBindTalentListRequest(
                next_key=next_key, page_size=page_size, talent_appid=talent_appid
            ).to_payload(),
            result_processor=account_response_parser(GetBindTalentListResponse),
        )
