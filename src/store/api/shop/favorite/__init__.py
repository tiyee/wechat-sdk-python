from typing import TYPE_CHECKING

from .shopfavorite import ShopfavoriteAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class Favorite:
    def __init__(self, client: "StoreClient") -> None:
        self.shopfavorite = ShopfavoriteAPI(client)
