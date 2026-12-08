# Generated from src/work/api/exmail/exmail.py by tools/generate_aio_api.py.
from .. import WorkAPI
from .account import AccountAPI
from .app import AppAPI
from .group import GroupAPI
from .mail import MailAPI
from .public_mail import PublicMailAPI
from .user_option import UserOptionAPI
from .vip import VipAPI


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
