# Generated from src/miniapp/api/b2b/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from wechat_sdk.miniapp.aio_api._base import MiniAppAPI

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
