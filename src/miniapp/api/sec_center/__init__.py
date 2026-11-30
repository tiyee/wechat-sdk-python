from typing import TYPE_CHECKING

from wechat_sdk.miniapp.base_api import MiniAppAPI

from .safety_control_capability import SafetyControlCapabilityAPI
from .sec_check import SecCheckAPI

if TYPE_CHECKING:
    from wechat_sdk.miniapp.client import MiniAppClient


class SecCenterAPI(MiniAppAPI):
    def __init__(self, client: "MiniAppClient") -> None:
        super().__init__(client)
        self.safety_control_capability = SafetyControlCapabilityAPI(client)
        self.sec_check = SecCheckAPI(client)
