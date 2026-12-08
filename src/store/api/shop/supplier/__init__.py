from typing import TYPE_CHECKING

from .auto import AutoAPI
from .order import OrderAPI
from .relation import RelationAPI

if TYPE_CHECKING:
    from ....client import StoreClient


class Supplier:
    def __init__(self, client: "StoreClient") -> None:
        self.auto = AutoAPI(client)
        self.order = OrderAPI(client)
        self.relation = RelationAPI(client)
