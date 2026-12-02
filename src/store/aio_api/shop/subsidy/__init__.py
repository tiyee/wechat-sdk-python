# Generated from src/store/api/shop/subsidy/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from .invoicing import InvoicingAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class Subsidy:
    def __init__(self, client: "StoreClient") -> None:
        self.invoicing = InvoicingAPI(client)
