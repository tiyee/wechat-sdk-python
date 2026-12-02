# Generated from src/miniapp/api/sec_center/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from wechat_sdk.miniapp.aio_api._base import MiniAppAPI

from .safety_control_capability import SafetyControlCapabilityAPI
from .sec_check import SecCheckAPI

if TYPE_CHECKING:
    from wechat_sdk.miniapp.client import MiniAppClient


class SecCenterAPI(MiniAppAPI):
    def __init__(self, client: "MiniAppClient") -> None:
        super().__init__(client)
        self.safety_control_capability = SafetyControlCapabilityAPI(client)
        self.sec_check = SecCheckAPI(client)
