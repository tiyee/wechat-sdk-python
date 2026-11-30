from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.favorite.shopfavorite import GetFavoritesCountResponse


class ShopfavoriteAPI(StoreAPI):
    @validate_request
    def getfavoritescount(self) -> AccountResponse[GetFavoritesCountResponse]:
        """接口英文名：GetFavoritesCount

        该接口用于获取店铺收藏的人数。

        :returns: GetFavoritesCountResponse 对象，包含 favor_uv_acc_shop_homepage、favor_uv_acc_order_detail、favor_uv_acc_product_detail、favor_uv_acc_other_scene 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetFavoritesCountResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/favorite/shopfavorite/api_getfavoritescount.md
        """
        return self._request(
            "POST",
            "/channels/ec/favorites/count/get",
            result_processor=account_response_parser(GetFavoritesCountResponse),
        )
