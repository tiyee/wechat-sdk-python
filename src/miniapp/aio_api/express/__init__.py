# Generated from src/miniapp/api/express/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from wechat_sdk.miniapp.aio_api._base import MiniAppAPI

from .express_by_business import ExpressByBusinessAPI
from .express_by_provider import ExpressByProviderAPI

if TYPE_CHECKING:
    from wechat_sdk.miniapp.client import MiniAppClient


class ExpressAPI(MiniAppAPI):
    def __init__(self, client: "MiniAppClient") -> None:
        super().__init__(client)
        self.express_by_business = ExpressByBusinessAPI(client)
        self.express_by_provider = ExpressByProviderAPI(client)
