# Generated from src/miniapp/api/live_broadcast/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from wechat_sdk.miniapp.aio_api._base import MiniAppAPI

from .commodity_management import CommodityManagementAPI
from .role_management import RoleManagementAPI
from .studio_management import StudioManagementAPI
from .subscribe_management import SubscribeManagementAPI

if TYPE_CHECKING:
    from wechat_sdk.miniapp.client import MiniAppClient


class LiveBroadcastAPI(MiniAppAPI):
    def __init__(self, client: "MiniAppClient") -> None:
        super().__init__(client)
        self.commodity_management = CommodityManagementAPI(client)
        self.role_management = RoleManagementAPI(client)
        self.studio_management = StudioManagementAPI(client)
        self.subscribe_management = SubscribeManagementAPI(client)
