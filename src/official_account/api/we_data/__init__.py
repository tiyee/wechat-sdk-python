"""微信公众号 we_data 接口分组。"""

from ....core import BaseWeChatClient
from .api import InterfaceDataAPI
from .mess import MessAPI
from .news import NewsAPI
from .user import UserAPI


class WeData:
    def __init__(self, client: BaseWeChatClient) -> None:
        self.api = InterfaceDataAPI(client)
        self.mess = MessAPI(client)
        self.news = NewsAPI(client)
        self.user = UserAPI(client)
