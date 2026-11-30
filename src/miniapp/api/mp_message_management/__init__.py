from typing import TYPE_CHECKING

from wechat_sdk.miniapp.base_api import MiniAppAPI

from .subscribe_message import SubscribeMessageAPI
from .updatable_message import UpdatableMessageAPI

if TYPE_CHECKING:
    from wechat_sdk.miniapp.client import MiniAppClient


class MpMessageManagementAPI(MiniAppAPI):
    def __init__(self, client: "MiniAppClient") -> None:
        super().__init__(client)
        self.subscribe_message = SubscribeMessageAPI(client)
        self.updatable_message = UpdatableMessageAPI(client)
