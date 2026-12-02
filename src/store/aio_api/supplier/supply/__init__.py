# Generated from src/store/api/supplier/supply/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from .freight_template import FreightTemplateAPI
from .supply_category import SupplyCategoryAPI
from .supply_order import SupplyOrderAPI
from .supply_product import SupplyProductAPI
from .supply_product_stock import SupplyProductStockAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class Supply:
    def __init__(self, client: "StoreClient") -> None:
        self.freight_template = FreightTemplateAPI(client)
        self.supply_category = SupplyCategoryAPI(client)
        self.supply_order = SupplyOrderAPI(client)
        self.supply_product = SupplyProductAPI(client)
        self.supply_product_stock = SupplyProductStockAPI(client)
