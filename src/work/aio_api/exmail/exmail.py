# Generated from src/work/api/exmail/exmail.py by tools/generate_aio_api.py.
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.aio_api.exmail.account import AccountAPI
from wechat_sdk.work.aio_api.exmail.app import AppAPI
from wechat_sdk.work.aio_api.exmail.group import GroupAPI
from wechat_sdk.work.aio_api.exmail.mail import MailAPI
from wechat_sdk.work.aio_api.exmail.public_mail import PublicMailAPI
from wechat_sdk.work.aio_api.exmail.user_option import UserOptionAPI
from wechat_sdk.work.aio_api.exmail.vip import VipAPI


class ExmailAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.account = AccountAPI(client)
        self.app = AppAPI(client)
        self.group = GroupAPI(client)
        self.mail = MailAPI(client)
        self.public_mail = self.publicmail = PublicMailAPI(client)
        self.user_option = self.useroption = UserOptionAPI(client)
        self.vip = VipAPI(client)
