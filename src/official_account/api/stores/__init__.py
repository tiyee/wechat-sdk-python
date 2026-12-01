"""微信公众号 stores 接口分组。"""

from ....core import BaseWeChatClient
from .mini_app import MiniAppAPI


class Stores:
    def __init__(self, client: BaseWeChatClient) -> None:
        self.mini_app = MiniAppAPI(client)

    @property
    def miniapp(self) -> MiniAppAPI:
        return self.mini_app
