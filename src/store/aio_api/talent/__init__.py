# Generated from src/store/api/talent/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from .basics import BasicsAPI
from .order import OrderAPI
from .window import WindowAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class Talent:
    def __init__(self, client: "StoreClient") -> None:
        self.basics = BasicsAPI(client)
        self.order = OrderAPI(client)
        self.window = WindowAPI(client)
