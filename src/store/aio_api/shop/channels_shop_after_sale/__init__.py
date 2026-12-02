# Generated from src/store/api/shop/channels_shop_after_sale/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from .after_sale import AfterSaleAPI
from .complaint import ComplaintAPI
from .guarantee import GuaranteeAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class ChannelsShopAfterSale:
    def __init__(self, client: "StoreClient") -> None:
        self.after_sale = AfterSaleAPI(client)
        self.complaint = ComplaintAPI(client)
        self.guarantee = GuaranteeAPI(client)
