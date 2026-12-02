# Generated from src/store/api/league_head_supplier/open_talent/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from .get_shop import GetShopAPI
from .window import WindowAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class OpenTalent:
    def __init__(self, client: "StoreClient") -> None:
        self.get_shop = GetShopAPI(client)
        self.window = WindowAPI(client)
