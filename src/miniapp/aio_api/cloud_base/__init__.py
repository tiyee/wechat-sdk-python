# Generated from src/miniapp/api/cloud_base/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from wechat_sdk.miniapp.aio_api._base import MiniAppAPI

from .database import DatabaseAPI
from .functions import FunctionsAPI
from .others import OthersAPI
from .storage import StorageAPI

if TYPE_CHECKING:
    from wechat_sdk.miniapp.client import MiniAppClient


class CloudBaseAPI(MiniAppAPI):
    def __init__(self, client: "MiniAppClient") -> None:
        super().__init__(client)
        self.database = DatabaseAPI(client)
        self.functions = FunctionsAPI(client)
        self.others = OthersAPI(client)
        self.storage = StorageAPI(client)
