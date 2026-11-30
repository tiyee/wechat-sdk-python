from typing import TYPE_CHECKING

from .dropship_order import DropshipOrderAPI
from .dropship_relation import DropshipRelationAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class Dropship:
    def __init__(self, client: "StoreClient") -> None:
        self.dropship_order = DropshipOrderAPI(client)
        self.dropship_relation = DropshipRelationAPI(client)
