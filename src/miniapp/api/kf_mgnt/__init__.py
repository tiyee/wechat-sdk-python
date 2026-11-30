from typing import TYPE_CHECKING

from wechat_sdk.miniapp.base_api import MiniAppAPI

from .kf_management import KfManagementAPI
from .kf_message import KfMessageAPI

if TYPE_CHECKING:
    from wechat_sdk.miniapp.client import MiniAppClient


class KfMgntAPI(MiniAppAPI):
    def __init__(self, client: "MiniAppClient") -> None:
        super().__init__(client)
        self.kf_management = KfManagementAPI(client)
        self.kf_message = KfMessageAPI(client)
