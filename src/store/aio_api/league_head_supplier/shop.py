# Generated from src/store/api/league_head_supplier/shop.py by tools/generate_aio_api.py.
"""微信小店团长与供货商店铺接口."""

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
    """微信小店团长与供货商店铺接口."""

    @renamed_keywords(shop_appid="shop_app_id")
    @validate_request
    async def get_product_detail(
        self, *, shop_app_id: str, product_id: int
    ) -> GetProductDetailResponse:
        """接口英文名：getproductdetail.

        该接口用于获取商品基础详情。

        Args:
            shop_app_id (str): 机构商品 所属小店appid。
            product_id (int): 商品id。

        Returns:
            GetProductDetailResponse: item 表示商品详情。

        Notes:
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
        """接口英文名：getsubscribeproduct.

        该接口用于获取订阅的商品列表。

        Args:
            page_size (int): 每页数量(不超过1000)。
            filter_criteria (Optional[JSON]): 筛选条件。

                - product_id（数值，商品id）
                - product_name（str，商品名称）
                - appid（str，店铺AppID）
            next_key (Optional[str]): 翻页参数，从第二页开始传，来源于上一页的返回值。
            need_total_num (Optional[bool]): 否需要返回符合条件的记录总数。

        Returns:
            GetSubscribeProductResponse: 包含 subscribe_info_list、total_num、next_key、has_more。

        Notes:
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
        """接口英文名：subscribeproduct.

        该接口用于订阅机构合作店铺的商品。

        Args:
            product_id (int): 要订阅的商品ID。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：unsubscribeproduct.

        该接口用于取消商品订阅。

        Args:
            product_id (int): 要取消订阅的商品ID。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：league_get_product_activity_info.

        该接口用于获取商品活动补贴信息。

        Args:
            product_id (int): 商品ID，必填。
            shop_app_id (str): 所属小店appid，必填。

        Returns:
            LeagueGetProductActivityInfoResponse: 包含 has_activity、product_activity_list。

        Notes:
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
