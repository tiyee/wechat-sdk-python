# Generated from src/store/api/supplier/delivery/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from .address import AddressAPI
from .electronic import ElectronicAPI
from .shipping import ShippingAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class Delivery:
    def __init__(self, client: "StoreClient") -> None:
        self.address = AddressAPI(client)
        self.electronic = ElectronicAPI(client)
        self.shipping = ShippingAPI(client)
