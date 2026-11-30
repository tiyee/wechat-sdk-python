from typing import TYPE_CHECKING

from .address import AddressAPI
from .delivery import DeliveryAPI
from .ewaybill import EwaybillAPI
from .merchant import MerchantAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class ChannelsShopDelivery:
    def __init__(self, client: "StoreClient") -> None:
        self.address = AddressAPI(client)
        self.delivery = DeliveryAPI(client)
        self.ewaybill = EwaybillAPI(client)
        self.merchant = MerchantAPI(client)
