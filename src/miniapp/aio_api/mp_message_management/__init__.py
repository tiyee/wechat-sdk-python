# Generated from src/miniapp/api/mp_message_management/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from wechat_sdk.miniapp.aio_api._base import MiniAppAPI

from .subscribe_message import SubscribeMessageAPI
from .updatable_message import UpdatableMessageAPI

if TYPE_CHECKING:
    from wechat_sdk.miniapp.client import MiniAppClient


class MpMessageManagementAPI(MiniAppAPI):
    def __init__(self, client: "MiniAppClient") -> None:
        super().__init__(client)
        self.subscribe_message = SubscribeMessageAPI(client)
        self.updatable_message = UpdatableMessageAPI(client)
