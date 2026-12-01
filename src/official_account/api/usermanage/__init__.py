"""微信公众号 usermanage 接口分组。"""

from ....core import BaseWeChatClient
from .changeopenid import ChangeOpenIDAPI
from .tag import TagAPI
from .userinfo import UserInfoAPI


class UserManage:
    def __init__(self, client: BaseWeChatClient) -> None:
        self.change_open_id = ChangeOpenIDAPI(client)
        self.tag = TagAPI(client)
        self.user_info = UserInfoAPI(client)

    @property
    def change_openid(self) -> ChangeOpenIDAPI:
        return self.change_open_id
