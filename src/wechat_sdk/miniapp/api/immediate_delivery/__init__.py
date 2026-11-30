from typing import TYPE_CHECKING

from wechat_sdk.miniapp.base_api import MiniAppAPI

from .deliver_by_business import DeliverByBusinessAPI
from .deliver_by_provider import DeliverByProviderAPI

if TYPE_CHECKING:
    from wechat_sdk.miniapp.client import MiniAppClient


class ImmediateDeliveryAPI(MiniAppAPI):
    def __init__(self, client: "MiniAppClient") -> None:
        super().__init__(client)
        self.deliver_by_business = DeliverByBusinessAPI(client)
        self.deliver_by_provider = DeliverByProviderAPI(client)
