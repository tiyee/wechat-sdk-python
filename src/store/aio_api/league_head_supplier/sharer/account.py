# Generated from src/store/api/league_head_supplier/sharer/account.py by tools/generate_aio_api.py.
"""微信小店分享员账号接口."""

from typing import Optional

from .....core.request import renamed_keywords, validate_request
from .....core.responses import response_parser
from ....models.league_head_supplier.sharer.account import (
    GetBindSharerListRequest,
    GetBindSharerListResponse,
    GetBindShopListRequest,
    GetBindShopListResponse,
    GetBindShopPromoterListRequest,
    GetBindShopPromoterListResponse,
    GetBindTalentListRequest,
    GetBindTalentListResponse,
    GetPromoterRegisterAndBindStatusRequest,
    GetPromoterRegisterAndBindStatusResponse,
    MmecPromoterHeadSupplierUnbindPromoterRequest,
    SetSharerCommissionInfoRequest,
    StatusResponse,
)
from ..._api import StoreAPI


class AccountAPI(StoreAPI):
    """微信小店分享员账号接口."""

    @renamed_keywords(sharer_openid="sharer_open_id", sharer_appid="sharer_app_id")
    @validate_request
    async def get_promoter_register_and_bind_status(
        self,
        *,
        is_simple_register: bool,
        sharer_open_id: Optional[str] = None,
        sharer_app_id: Optional[str] = None,
    ) -> GetPromoterRegisterAndBindStatusResponse:
        """接口英文名：getpromoterregisterandbindstatus.

        该接口用于获取推客的注册状态以及和机构的绑定状态。

        Args:
            is_simple_register (bool): 是否简易注册。简易注册允许推客使用机构自行分佣；使用平台分佣时，推客须开通商户号作为收款账户。
            sharer_open_id (Optional[str]): 推客在小程序中的 openid。
            sharer_app_id (Optional[str]): 推客在微信电商平台注册的身份标识，和 sharer_openid 二选一。

        Returns:
            GetPromoterRegisterAndBindStatusResponse: 包含 bind_status、register_status、register_business_type、register_query_string 等字段。

        Notes:
            https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_getpromoterregisterandbindstatus.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_promoter_register_and_bind_status",
            json=GetPromoterRegisterAndBindStatusRequest(
                sharer_openid=sharer_open_id,
                sharer_appid=sharer_app_id,
                is_simple_register=is_simple_register,
            ).to_payload(),
            result_processor=response_parser(GetPromoterRegisterAndBindStatusResponse),
        )

    @renamed_keywords(sharer_appid="sharer_app_id")
    @validate_request
    async def set_sharer_commission_info(
        self, *, sharer_app_id: str, commission_ratio: int, commission_type: int
    ) -> StatusResponse:
        """接口英文名：setsharercommissioninfo.

        该接口用于设置推客的分佣类型和比例。

        Args:
            sharer_app_id (str): 推客在微信电商平台注册的身份标识。
            commission_ratio (int): 平台分佣时的分佣比例，范围为【100000 - 1000000】，代表【10%-100%】。
            commission_type (int): 分佣类型【 0：平台分佣， 1:机构自己分佣】。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_setsharercommissioninfo.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/set_sharer_commission_info",
            json=SetSharerCommissionInfoRequest(
                sharer_appid=sharer_app_id,
                commission_ratio=commission_ratio,
                commission_type=commission_type,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(sharer_appid="sharer_app_id", sharer_openid="sharer_open_id")
    @validate_request
    async def get_bind_sharer_list(
        self,
        *,
        page_size: int,
        next_key: Optional[str] = None,
        sharer_app_id: Optional[str] = None,
        sharer_open_id: Optional[str] = None,
    ) -> GetBindSharerListResponse:
        """接口英文名：getbindsharerlist.

        该接口用于获取机构绑定的推客信息。

        Args:
            page_size (int): 一页获取多少个推客，最大 20。
            next_key (Optional[str]): 分页参数，第一页为空，后面返回前面一页返回的数据。
            sharer_app_id (Optional[str]): 查询某个推客，传入推客的appid。
            sharer_open_id (Optional[str]): 查询某个推客，传入推客的小程序openid。

        Returns:
            GetBindSharerListResponse: 包含 sharer_info_list、next_key。

        Notes:
            https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_getbindsharerlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_bind_sharer_list",
            json=GetBindSharerListRequest(
                next_key=next_key,
                page_size=page_size,
                sharer_appid=sharer_app_id,
                sharer_openid=sharer_open_id,
            ).to_payload(),
            result_processor=response_parser(GetBindSharerListResponse),
        )

    @renamed_keywords(sharer_appid="sharer_app_id")
    @validate_request
    async def mmec_promoter_head_supplier_unbind_promoter(
        self, *, sharer_app_id: str
    ) -> StatusResponse:
        """接口英文名：mmecpromoter_headsupplier_unbind_promoter.

        该接口用于机构解绑推客。

        Args:
            sharer_app_id (str): 推客的appid。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_mmecpromoter_headsupplier_unbind_promoter.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/headsupplier_unbind_promoter",
            json=MmecPromoterHeadSupplierUnbindPromoterRequest(
                sharer_appid=sharer_app_id
            ).to_payload(),
            inject_access_token=False,
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_bind_shop_list(
        self, *, page_size: int, next_key: Optional[str] = None
    ) -> GetBindShopListResponse:
        """接口英文名：getbindshoplist.

        该接口用于获取合作的小店列表。

        Args:
            page_size (int): 一页获取多少个合作小店，最大 10。
            next_key (Optional[str]): 分页参数，第一页为空，后面返回前面一页返回的数据。

        Returns:
            GetBindShopListResponse: 包含 next_key、shop_list、has_more。

        Notes:
            https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_getbindshoplist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_bind_shop_list",
            json=GetBindShopListRequest(
                next_key=next_key, page_size=page_size
            ).to_payload(),
            result_processor=response_parser(GetBindShopListResponse),
        )

    @renamed_keywords(shop_appid="shop_app_id")
    @validate_request
    async def get_bind_shop_promoter_list(
        self, *, page_size: int, shop_app_id: str, next_key: Optional[str] = None
    ) -> GetBindShopPromoterListResponse:
        """接口英文名：getbindshoppromoterlist.

        该接口用于获取合作小店的关联账号列表。

        Args:
            page_size (int): 一页获取多少个关联账号，最大 10。
            shop_app_id (str): 小店appid。
            next_key (Optional[str]): 分页参数，第一页为空，后面返回前面一页返回的数据。

        Returns:
            GetBindShopPromoterListResponse: 包含 next_key、promoter_list、has_more。

        Notes:
            https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_getbindshoppromoterlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_bind_shop_promoter_list",
            json=GetBindShopPromoterListRequest(
                next_key=next_key, page_size=page_size, shop_appid=shop_app_id
            ).to_payload(),
            result_processor=response_parser(GetBindShopPromoterListResponse),
        )

    @renamed_keywords(talent_appid="talent_app_id")
    @validate_request
    async def get_bind_talent_list(
        self,
        *,
        page_size: int,
        next_key: Optional[str] = None,
        talent_app_id: Optional[str] = None,
    ) -> GetBindTalentListResponse:
        """接口英文名：getbindtalentlist.

        该接口用于获取合作的带货者列表。

        Args:
            page_size (int): 一页获取多少个合作带货者，最大 10。
            next_key (Optional[str]): 分页参数，第一页为空，后面返回前面一页返回的数据。
            talent_app_id (Optional[str]): 查询某个合作的带货者 appid。

        Returns:
            GetBindTalentListResponse: 包含 next_key、talent_list、has_more。

        Notes:
            https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_getbindtalentlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_bind_talent_list",
            json=GetBindTalentListRequest(
                next_key=next_key, page_size=page_size, talent_appid=talent_app_id
            ).to_payload(),
            result_processor=response_parser(GetBindTalentListResponse),
        )
