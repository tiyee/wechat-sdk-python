from typing import TYPE_CHECKING

from .balance import BalanceAPI
from .basic import BasicAPI
from .category import CategoryAPI
from .head_supplier import HeadSupplierAPI
from .open_talent import OpenTalent
from .order import OrderAPI
from .sharer import Sharer
from .shop import ShopAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class LeagueHeadSupplier:
    def __init__(self, client: "StoreClient") -> None:
        self.balance = BalanceAPI(client)
        self.basic = BasicAPI(client)
        self.category = CategoryAPI(client)
        self.head_supplier = HeadSupplierAPI(client)
        self.open_talent = OpenTalent(client)
        self.order = OrderAPI(client)
        self.sharer = Sharer(client)
        self.shop = ShopAPI(client)
