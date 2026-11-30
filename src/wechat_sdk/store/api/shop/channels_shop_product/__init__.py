from typing import TYPE_CHECKING

from .gift import GiftAPI
from .giftactivity import GiftactivityAPI
from .limiteddiscounttask import LimiteddiscounttaskAPI
from .shop import ShopAPI
from .stock import StockAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class ChannelsShopProduct:
    def __init__(self, client: "StoreClient") -> None:
        self.gift = GiftAPI(client)
        self.giftactivity = GiftactivityAPI(client)
        self.limiteddiscounttask = LimiteddiscounttaskAPI(client)
        self.shop = ShopAPI(client)
        self.stock = StockAPI(client)
