# Generated from src/miniapp/api/immediate_delivery/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from wechat_sdk.miniapp.aio_api._base import MiniAppAPI

from .deliver_by_business import DeliverByBusinessAPI
from .deliver_by_provider import DeliverByProviderAPI

if TYPE_CHECKING:
    from wechat_sdk.miniapp.client import MiniAppClient


class ImmediateDeliveryAPI(MiniAppAPI):
    def __init__(self, client: "MiniAppClient") -> None:
        super().__init__(client)
        self.deliver_by_business = DeliverByBusinessAPI(client)
        self.deliver_by_provider = DeliverByProviderAPI(client)
