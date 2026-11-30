from typing import TYPE_CHECKING

from .getshop import GetshopAPI
from .window import WindowAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class Opentalent:
    def __init__(self, client: "StoreClient") -> None:
        self.getshop = GetshopAPI(client)
        self.window = WindowAPI(client)
