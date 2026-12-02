# Generated from src/store/api/shop/homepage/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from .background import BackgroundAPI
from .banner import BannerAPI
from .shop_type import ShopTypeAPI
from .store_window import StoreWindowAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class Homepage:
    def __init__(self, client: "StoreClient") -> None:
        self.background = BackgroundAPI(client)
        self.banner = BannerAPI(client)
        self.shop_type = ShopTypeAPI(client)
        self.store_window = StoreWindowAPI(client)
