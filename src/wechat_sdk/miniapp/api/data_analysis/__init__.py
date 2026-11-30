from typing import TYPE_CHECKING

from wechat_sdk.miniapp.base_api import MiniAppAPI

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
