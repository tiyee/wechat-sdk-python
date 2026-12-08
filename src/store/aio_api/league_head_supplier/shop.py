# Generated from src/store/api/league_head_supplier/shop.py by tools/generate_aio_api.py.
from typing import Optional

from ....core.request import JSON, renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.league_head_supplier.shop import (
    GetProductDetailRequest,
    GetProductDetailResponse,
    GetSubscribeProductRequest,
    GetSubscribeProductResponse,
    LeagueGetProductActivityInfoRequest,
    LeagueGetProductActivityInfoResponse,
    StatusResponse,
    SubscribeProductRequest,
    UnsubscribeProductRequest,
)
from .._api import StoreAPI


class ShopAPI(StoreAPI):
    @renamed_keywords(shop_appid="shop_app_id")
    @validate_request
    async def get_product_detail(
        self, *, shop_app_id: str, product_id: int
    ) -> GetProductDetailResponse:
        """接口英文名：getproductdetail

        该接口用于获取商品基础详情。

        :param shop_app_id: 机构商品 所属小店appid。
        :type shop_app_id: str
        :param product_id: 商品id。
        :type product_id: int
        :returns: GetProductDetailResponse 对象中的 item 表示商品详情。
        :rtype: GetProductDetailResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/shop/api_getproductdetail.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/productdetail/get",
            json=GetProductDetailRequest(
                shop_appid=shop_app_id, product_id=product_id
            ).to_payload(),
            result_processor=response_parser(GetProductDetailResponse),
        )

    @renamed_keywords(filter="filter_criteria")
    @validate_request
    async def get_subscribe_product(
        self,
        *,
        page_size: int,
        filter_criteria: Optional[JSON] = None,
        next_key: Optional[str] = None,
        need_total_num: Optional[bool] = None,
    ) -> GetSubscribeProductResponse:
        """接口英文名：getsubscribeproduct

        该接口用于获取订阅的商品列表。

        :param page_size: 每页数量(不超过1000)。
        :type page_size: int
        :param filter_criteria: 筛选条件。

            - product_id（数值，商品id）
            - product_name（str，商品名称）
            - appid（str，店铺AppID）

        :type filter_criteria: Optional[JSON]
        :param next_key: 翻页参数，从第二页开始传，来源于上一页的返回值。
        :type next_key: Optional[str]
        :param need_total_num: 否需要返回符合条件的记录总数。
        :type need_total_num: Optional[bool]
        :returns: GetSubscribeProductResponse 对象，包含 subscribe_info_list、total_num、next_key、has_more。
        :rtype: GetSubscribeProductResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/shop/api_getsubscribeproduct.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/subscription/getsubscribe",
            json=GetSubscribeProductRequest(
                filter=filter_criteria,
                page_size=page_size,
                next_key=next_key,
                need_total_num=need_total_num,
            ).to_payload(),
            result_processor=response_parser(GetSubscribeProductResponse),
        )

    @validate_request
    async def subscribe_product(self, *, product_id: int) -> StatusResponse:
        """接口英文名：subscribeproduct

        该接口用于订阅机构合作店铺的商品。

        :param product_id: 要订阅的商品ID。
        :type product_id: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/shop/api_subscribeproduct.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/subscription/subscribe",
            json=SubscribeProductRequest(product_id=product_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def unsubscribe_product(self, *, product_id: int) -> StatusResponse:
        """接口英文名：unsubscribeproduct

        该接口用于取消商品订阅。

        :param product_id: 要取消订阅的商品ID。
        :type product_id: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/shop/api_unsubscribeproduct.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/subscription/unsubscribe",
            json=UnsubscribeProductRequest(product_id=product_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(shop_appid="shop_app_id")
    @validate_request
    async def league_get_product_activity_info(
        self, *, product_id: int, shop_app_id: str
    ) -> LeagueGetProductActivityInfoResponse:
        """接口英文名：league_get_product_activity_info

        该接口用于获取商品活动补贴信息。

        :param product_id: 商品ID，必填。
        :type product_id: int
        :param shop_app_id: 所属小店appid，必填。
        :type shop_app_id: str
        :returns: LeagueGetProductActivityInfoResponse 对象，包含 has_activity、product_activity_list。
        :rtype: LeagueGetProductActivityInfoResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/shop/api_league_get_product_activity_info.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/product/getactivity",
            json=LeagueGetProductActivityInfoRequest(
                product_id=product_id, shop_appid=shop_app_id
            ).to_payload(),
            result_processor=response_parser(LeagueGetProductActivityInfoResponse),
        )
