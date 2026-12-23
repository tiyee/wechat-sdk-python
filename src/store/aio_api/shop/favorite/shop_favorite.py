# Generated from src/store/api/shop/favorite/shop_favorite.py by tools/generate_aio_api.py.
"""微信小店店铺收藏接口."""

from .....core.request import validate_request
from .....core.responses import response_parser
from ....models.shop.favorite.shop_favorite import (
    GetFavoritesCountResponse,
)
from ..._api import StoreAPI


class ShopFavoriteAPI(StoreAPI):
    """微信小店店铺收藏接口."""

    @validate_request
    async def get_favorites_count(self) -> GetFavoritesCountResponse:
        """接口英文名：GetFavoritesCount.

        该接口用于获取店铺收藏的人数。

        Returns:
            GetFavoritesCountResponse: 包含 favor_uv_acc_shop_homepage、favor_uv_acc_order_detail、favor_uv_acc_product_detail、favor_uv_acc_other_scene 等字段。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/favorite/shopfavorite/api_getfavoritescount.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/favorites/count/get",
            result_processor=response_parser(GetFavoritesCountResponse),
        )
