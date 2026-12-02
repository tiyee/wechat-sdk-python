# Generated from src/store/api/shop/favorite/shop_favorite.py by tools/generate_aio_api.py.
from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.store.aio_api._api import StoreAPI
from wechat_sdk.store.models.shop.favorite.shop_favorite import (
    GetFavoritesCountResponse,
)


class ShopFavoriteAPI(StoreAPI):
    @validate_request
    async def get_favorites_count(self) -> GetFavoritesCountResponse:
        """接口英文名：GetFavoritesCount

        该接口用于获取店铺收藏的人数。

        :returns: GetFavoritesCountResponse 对象，包含 favor_uv_acc_shop_homepage、favor_uv_acc_order_detail、favor_uv_acc_product_detail、favor_uv_acc_other_scene 等字段。
        :rtype: GetFavoritesCountResponse

        https://developers.weixin.qq.com/doc/store/shop/API/favorite/shopfavorite/api_getfavoritescount.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/favorites/count/get",
            result_processor=response_parser(GetFavoritesCountResponse),
        )
