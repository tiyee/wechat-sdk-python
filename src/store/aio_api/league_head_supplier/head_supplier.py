# Generated from src/store/api/league_head_supplier/head_supplier.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.store.aio_api._api import StoreAPI
from wechat_sdk.store.models.league_head_supplier.head_supplier import (
    GetShopListRequest,
    GetShopListResponse,
    GetShopLockTimeRequest,
    GetShopLockTimeResponse,
    GetShopRequest,
    GetShopResponse,
    StatusResponse,
    UpdateHsRelationRequest,
)


class HeadSupplierAPI(StoreAPI):
    @renamed_keywords(appid="app_id")
    @validate_request
    async def get_shop(self, *, app_id: str) -> GetShopResponse:
        """接口英文名：getshop

        该接口用于获取合作小店详情。

        :param app_id: 小店的appid。
        :type app_id: str
        :returns: GetShopResponse 对象中的 shop_detail 表示小店详情。
        :rtype: GetShopResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/headsupplier/api_getshop.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/shop/get",
            json=GetShopRequest(appid=app_id).to_payload(),
            result_processor=response_parser(GetShopResponse),
        )

    @validate_request
    async def get_shop_list(
        self, *, page_size: int, next_key: Optional[str] = None
    ) -> GetShopListResponse:
        """接口英文名：getshoplist

        该接口用于获取合作小店列表。

        :param page_size: 获取小店数量（不超过30）。
        :type page_size: int
        :param next_key: 由上次请求返回，顺序翻页时需要传入, 会从上次返回的结果往后翻一页。
        :type next_key: Optional[str]
        :returns: GetShopListResponse 对象，包含 shop_list、next_key、has_more。
        :rtype: GetShopListResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/headsupplier/api_getshoplist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/shop/list/get",
            json=GetShopListRequest(
                page_size=page_size, next_key=next_key
            ).to_payload(),
            result_processor=response_parser(GetShopListResponse),
        )

    @renamed_keywords(shop_appid="shop_app_id")
    @validate_request
    async def get_shop_lock_time(self, *, shop_app_id: str) -> GetShopLockTimeResponse:
        """接口英文名：getshoplocktime

        该接口用于获取店铺自定义的推广锁客时效。

        :param shop_app_id: 指定查询的店铺。
        :type shop_app_id: str
        :returns: GetShopLockTimeResponse 对象，包含 shop_setting_product_click_lock_day、shop_setting_product_order_lock_day、shop_setting_content_click_lock_day、shop_setting_content_order_lock_day 等字段。
        :rtype: GetShopLockTimeResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/headsupplier/api_getshoplocktime.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/lockcustomertime/getlocktime",
            json=GetShopLockTimeRequest(shop_appid=shop_app_id).to_payload(),
            result_processor=response_parser(GetShopLockTimeResponse),
        )

    @renamed_keywords(
        to_shop_appid="to_shop_app_id", to_head_supplier_appid="to_head_supplier_app_id"
    )
    @validate_request
    async def update_hs_relation(
        self,
        *,
        object_type: int,
        to_shop_app_id: Optional[str] = None,
        to_head_supplier_app_id: Optional[str] = None,
        hs_update_type: Optional[int] = None,
        shop_update_type: Optional[int] = None,
    ) -> StatusResponse:
        """接口英文名：update_hs_relation

        该接口用于更新机构合作关系。

        :param object_type: 对象类型 1: 机构 2: 店铺。
        :type object_type: int
        :param to_shop_app_id: 对象类型为店铺时，必填。
        :type to_shop_app_id: Optional[str]
        :param to_head_supplier_app_id: 对象类型为机构时，必填。
        :type to_head_supplier_app_id: Optional[str]
        :param hs_update_type: 对象类型为机构时，必填 1: 邀请 2: 通过 3: 不通过 4: 取消邀请 5: 取消合作。
        :type hs_update_type: Optional[int]
        :param shop_update_type: 对象类型为店铺时，必填 1: 结束合作 2: 拒绝 3: 通过。
        :type shop_update_type: Optional[int]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/headsupplier/api_update_hs_relation.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/headsupplierrelation/update",
            json=UpdateHsRelationRequest(
                object_type=object_type,
                to_shop_appid=to_shop_app_id,
                to_head_supplier_appid=to_head_supplier_app_id,
                hs_update_type=hs_update_type,
                shop_update_type=shop_update_type,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
