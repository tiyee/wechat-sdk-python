from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.api.exmail.account import AccountAPI
from wechat_sdk.work.api.exmail.app import AppAPI
from wechat_sdk.work.api.exmail.group import GroupAPI
from wechat_sdk.work.api.exmail.mail import MailAPI
from wechat_sdk.work.api.exmail.publicmail import PublicmailAPI
from wechat_sdk.work.api.exmail.useroption import UseroptionAPI
from wechat_sdk.work.api.exmail.vip import VipAPI


class ExmailAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.account = AccountAPI(client)
        self.app = AppAPI(client)
        self.group = GroupAPI(client)
        self.mail = MailAPI(client)
        self.public_mail = self.publicmail = PublicmailAPI(client)
        self.user_option = self.useroption = UseroptionAPI(client)
        self.vip = VipAPI(client)
