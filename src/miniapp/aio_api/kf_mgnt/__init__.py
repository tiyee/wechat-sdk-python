# Generated from src/miniapp/api/kf_mgnt/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from .._base import MiniAppAPI
from .kf_management import KfManagementAPI
from .kf_message import KfMessageAPI

if TYPE_CHECKING:
    from ...client import MiniAppClient


class KfMgntAPI(MiniAppAPI):
    def __init__(self, client: "MiniAppClient") -> None:
        super().__init__(client)
        self.kf_management = KfManagementAPI(client)
        self.kf_message = KfMessageAPI(client)
