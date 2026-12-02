# Generated from src/store/api/shop/wxa_member/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from .shop import ShopAPI
from .wxa import WxaAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class WxaMember:
    def __init__(self, client: "StoreClient") -> None:
        self.shop = ShopAPI(client)
        self.wxa = WxaAPI(client)
