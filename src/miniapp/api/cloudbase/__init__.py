from typing import TYPE_CHECKING

from wechat_sdk.miniapp.base_api import MiniAppAPI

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
