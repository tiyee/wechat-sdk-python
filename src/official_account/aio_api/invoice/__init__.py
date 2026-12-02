# Generated from src/official_account/api/invoice/__init__.py by tools/generate_aio_api.py.
"""微信公众号 invoice 接口分组。"""

from ....core import BaseWeChatClient
from .auth import AuthAPI
from .fiscal_receipt import FiscalReceiptAPI
from .name import NameAPI
from .platform import PlatformAPI
from .reimburser import ReimburserAPI


class Invoice:
    def __init__(self, client: BaseWeChatClient) -> None:
        self.auth = AuthAPI(client)
        self.platform = PlatformAPI(client)
        self.reimburser = ReimburserAPI(client)
        self.name = NameAPI(client)
        self.reimbursement = ReimburserAPI(client)
        self.fiscal_receipt = FiscalReceiptAPI(client)
