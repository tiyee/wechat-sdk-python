# Generated from src/store/api/supplier/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from .account import AccountAPI
from .basics import BasicsAPI
from .delivery import Delivery
from .dropship import Dropship
from .supply import Supply

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class Supplier:
    def __init__(self, client: "StoreClient") -> None:
        self.account = AccountAPI(client)
        self.basics = BasicsAPI(client)
        self.delivery = Delivery(client)
        self.dropship = Dropship(client)
        self.supply = Supply(client)
