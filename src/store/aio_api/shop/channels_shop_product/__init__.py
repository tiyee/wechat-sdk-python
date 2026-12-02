# Generated from src/store/api/shop/channels_shop_product/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from .gift import GiftAPI
from .gift_activity import GiftActivityAPI
from .limited_discount_task import LimitedDiscountTaskAPI
from .shop import ShopAPI
from .stock import StockAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class ChannelsShopProduct:
    def __init__(self, client: "StoreClient") -> None:
        self.gift = GiftAPI(client)
        self.gift_activity = GiftActivityAPI(client)
        self.limited_discount_task = LimitedDiscountTaskAPI(client)
        self.shop = ShopAPI(client)
        self.stock = StockAPI(client)
