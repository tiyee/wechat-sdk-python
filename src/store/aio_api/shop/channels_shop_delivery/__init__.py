# Generated from src/store/api/shop/channels_shop_delivery/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from .address import AddressAPI
from .delivery import DeliveryAPI
from .e_waybill import EWaybillAPI
from .merchant import MerchantAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class ChannelsShopDelivery:
    def __init__(self, client: "StoreClient") -> None:
        self.address = AddressAPI(client)
        self.delivery = DeliveryAPI(client)
        self.e_waybill = EWaybillAPI(client)
        self.merchant = MerchantAPI(client)
