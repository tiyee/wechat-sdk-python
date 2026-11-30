from typing import TYPE_CHECKING

from .bank import BankAPI
from .funds import FundsAPI
from .qrcode import QrcodeAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class Funds:
    def __init__(self, client: "StoreClient") -> None:
        self.bank = BankAPI(client)
        self.funds = FundsAPI(client)
        self.qrcode = QrcodeAPI(client)
