"""微信公众号 usermanage 接口分组。"""

from ....core import BaseWeChatClient
from .changeopenid import ChangeOpenIDAPI
from .tag import TagAPI
from .userinfo import UserInfoAPI


class Usermanage:
    def __init__(self, client: BaseWeChatClient) -> None:
        self.changeopenid = ChangeOpenIDAPI(client)
        self.tag = TagAPI(client)
        self.userinfo = UserInfoAPI(client)
