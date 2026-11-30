"""微信公众号 stores 接口分组。"""

from ....core import BaseWeChatClient
from .miniapp import MiniAppAPI


class Stores:
    def __init__(self, client: BaseWeChatClient) -> None:
        self.miniapp = MiniAppAPI(client)
