# Generated from src/channels/api/local_life/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from .automatically import AutomaticallyAPI
from .cancel import CancelAPI
from .funds import FundsAPI
from .purchasing import PurchasingAPI
from .shop import ShopAPI
from .useing import UseingAPI
from .voucher import VoucherAPI

if TYPE_CHECKING:
    from ...client import ChannelsClient


class LocalLife:
    def __init__(self, client: "ChannelsClient") -> None:
        self.shop = ShopAPI(client)
        self.voucher = VoucherAPI(client)
        self.purchasing = PurchasingAPI(client)
        self.useing = UseingAPI(client)
        self.cancel = CancelAPI(client)
        self.funds = FundsAPI(client)
        self.automatically = AutomaticallyAPI(client)
