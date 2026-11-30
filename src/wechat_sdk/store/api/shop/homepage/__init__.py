from typing import TYPE_CHECKING

from .background import BackgroundAPI
from .banner import BannerAPI
from .shoptype import ShoptypeAPI
from .storewindow import StorewindowAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class Homepage:
    def __init__(self, client: "StoreClient") -> None:
        self.background = BackgroundAPI(client)
        self.banner = BannerAPI(client)
        self.shoptype = ShoptypeAPI(client)
        self.storewindow = StorewindowAPI(client)
