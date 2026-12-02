# Generated from src/store/api/shop/favorite/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from .shop_favorite import ShopFavoriteAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class Favorite:
    def __init__(self, client: "StoreClient") -> None:
        self.shop_favorite = ShopFavoriteAPI(client)
