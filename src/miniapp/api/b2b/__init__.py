from typing import TYPE_CHECKING

from wechat_sdk.miniapp.base_api import MiniAppAPI

from .bill import BillAPI
from .notify import NotifyAPI
from .store_assistant import StoreAssistantAPI

if TYPE_CHECKING:
    from wechat_sdk.miniapp.client import MiniAppClient


class B2BAPI(MiniAppAPI):
    def __init__(self, client: "MiniAppClient") -> None:
        super().__init__(client)
        self.bill = BillAPI(client)
        self.notify = NotifyAPI(client)
        self.store_assistant = StoreAssistantAPI(client)
