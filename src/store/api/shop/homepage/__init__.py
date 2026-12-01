from typing import TYPE_CHECKING

from .background import BackgroundAPI
from .banner import BannerAPI
from .shoptype import ShopTypeAPI
from .storewindow import StoreWindowAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class Homepage:
    def __init__(self, client: "StoreClient") -> None:
        self.background = BackgroundAPI(client)
        self.banner = BannerAPI(client)
        self.shop_type = ShopTypeAPI(client)
        self.store_window = StoreWindowAPI(client)
