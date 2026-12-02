# Generated from src/store/api/shop/league/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from .item import ItemAPI
from .promoter import PromoterAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class League:
    def __init__(self, client: "StoreClient") -> None:
        self.item = ItemAPI(client)
        self.promoter = PromoterAPI(client)
