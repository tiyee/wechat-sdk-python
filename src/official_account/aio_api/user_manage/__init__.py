# Generated from src/official_account/api/user_manage/__init__.py by tools/generate_aio_api.py.
"""微信公众号 user_manage 接口分组。"""

from ....core import BaseWeChatClient
from .change_open_id import ChangeOpenIDAPI
from .tag import TagAPI
from .user_info import UserInfoAPI


class UserManage:
    def __init__(self, client: BaseWeChatClient) -> None:
        self.change_open_id = ChangeOpenIDAPI(client)
        self.tag = TagAPI(client)
        self.user_info = UserInfoAPI(client)

    @property
    def change_openid(self) -> ChangeOpenIDAPI:
        return self.change_open_id
