from typing import TYPE_CHECKING

from wechat_sdk.miniapp.base_api import MiniAppAPI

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
