# Generated from src/miniapp/api/data_analysis/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from wechat_sdk.miniapp.aio_api._base import MiniAppAPI

from .others import OthersAPI
from .visit_retain import VisitRetainAPI
from .visit_trend import VisitTrendAPI

if TYPE_CHECKING:
    from wechat_sdk.miniapp.client import MiniAppClient


class DataAnalysisAPI(MiniAppAPI):
    def __init__(self, client: "MiniAppClient") -> None:
        super().__init__(client)
        self.others = OthersAPI(client)
        self.visit_retain = VisitRetainAPI(client)
        self.visit_trend = VisitTrendAPI(client)
