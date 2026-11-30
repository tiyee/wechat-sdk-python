from typing import TYPE_CHECKING

from .apimgnt import Apimgnt
from .brand import BrandAPI
from .category_rule import CategoryRuleAPI
from .channels_shop_aftersale import ChannelsShopAftersale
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
from .miniandstore import Miniandstore
from .platformkf import PlatformkfAPI
from .qic import QicAPI
from .storemanage import StoremanageAPI
from .subsidy import Subsidy
from .supplier import Supplier
from .supply import SupplyAPI
from .vip import VipAPI
from .warehouse import WarehouseAPI
from .wecom import WecomAPI
from .wxamember import Wxamember

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class Shop:
    def __init__(self, client: "StoreClient") -> None:
        self.apimgnt = Apimgnt(client)
        self.brand = BrandAPI(client)
        self.category_rule = CategoryRuleAPI(client)
        self.channels_shop_aftersale = ChannelsShopAftersale(client)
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
        self.miniandstore = Miniandstore(client)
        self.platformkf = PlatformkfAPI(client)
        self.qic = QicAPI(client)
        self.storemanage = StoremanageAPI(client)
        self.subsidy = Subsidy(client)
        self.supplier = Supplier(client)
        self.supply = SupplyAPI(client)
        self.vip = VipAPI(client)
        self.warehouse = WarehouseAPI(client)
        self.wecom = WecomAPI(client)
        self.wxamember = Wxamember(client)
