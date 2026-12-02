# Generated from src/miniapp/api/user_info/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from wechat_sdk.miniapp.aio_api._base import MiniAppAPI

from .basic_info import BasicInfoAPI
from .internet import InternetAPI
from .phone_number import PhoneNumberAPI

if TYPE_CHECKING:
    from wechat_sdk.miniapp.client import MiniAppClient


class UserInfoAPI(MiniAppAPI):
    def __init__(self, client: "MiniAppClient") -> None:
        super().__init__(client)
        self.basic_info = BasicInfoAPI(client)
        self.internet = InternetAPI(client)
        self.phone_number = PhoneNumberAPI(client)
