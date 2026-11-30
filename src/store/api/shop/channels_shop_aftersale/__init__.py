from typing import TYPE_CHECKING

from .aftersale import AftersaleAPI
from .complaint import ComplaintAPI
from .guarantee import GuaranteeAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class ChannelsShopAftersale:
    def __init__(self, client: "StoreClient") -> None:
        self.aftersale = AftersaleAPI(client)
        self.complaint = ComplaintAPI(client)
        self.guarantee = GuaranteeAPI(client)
