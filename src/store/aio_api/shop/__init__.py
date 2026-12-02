# Generated from src/store/api/shop/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from .api_mgnt import ApiMgnt
from .brand import BrandAPI
from .category_rule import CategoryRuleAPI
from .channels_shop_after_sale import ChannelsShopAfterSale
from .channels_shop_category import ChannelsShopCategoryAPI
from .channels_shop_delivery import ChannelsShopDelivery
from .channels_shop_order import ChannelsShopOrderAPI
from .channels_shop_product import ChannelsShopProduct
from .compass import CompassAPI
from .coupon import CouponAPI
from .favorite import Favorite
from .funds import Funds
from .homepage import Homepage
from .kf import KfAPI
from .league import League
from .mini_and_store import MiniAndStore
from .platform_kf import PlatformKfAPI
from .qic import QicAPI
from .store_manage import StoreManageAPI
from .subsidy import Subsidy
from .supplier import Supplier
from .supply import SupplyAPI
from .vip import VipAPI
from .warehouse import WarehouseAPI
from .wecom import WeComAPI
from .wxa_member import WxaMember

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class Shop:
    def __init__(self, client: "StoreClient") -> None:
        self.api_mgnt = ApiMgnt(client)
        self.brand = BrandAPI(client)
        self.category_rule = CategoryRuleAPI(client)
        self.channels_shop_after_sale = ChannelsShopAfterSale(client)
        self.channels_shop_category = ChannelsShopCategoryAPI(client)
        self.channels_shop_delivery = ChannelsShopDelivery(client)
        self.channels_shop_order = ChannelsShopOrderAPI(client)
        self.channels_shop_product = ChannelsShopProduct(client)
        self.compass = CompassAPI(client)
        self.coupon = CouponAPI(client)
        self.favorite = Favorite(client)
        self.funds = Funds(client)
        self.homepage = Homepage(client)
        self.kf = KfAPI(client)
        self.league = League(client)
        self.mini_and_store = MiniAndStore(client)
        self.platform_kf = PlatformKfAPI(client)
        self.qic = QicAPI(client)
        self.store_manage = StoreManageAPI(client)
        self.subsidy = Subsidy(client)
        self.supplier = Supplier(client)
        self.supply = SupplyAPI(client)
        self.vip = VipAPI(client)
        self.warehouse = WarehouseAPI(client)
        self.wecom = WeComAPI(client)
        self.wxa_member = WxaMember(client)
