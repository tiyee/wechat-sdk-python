from typing import TYPE_CHECKING

from .invoicing import InvoicingAPI

if TYPE_CHECKING:
    from ....client import StoreClient


class Subsidy:
    def __init__(self, client: "StoreClient") -> None:
        self.invoicing = InvoicingAPI(client)
