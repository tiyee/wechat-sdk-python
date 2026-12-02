# Generated from src/store/api/shop/funds/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from .bank import BankAPI
from .funds import FundsAPI
from .qr_code import QrCodeAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class Funds:
    def __init__(self, client: "StoreClient") -> None:
        self.bank = BankAPI(client)
        self.funds = FundsAPI(client)
        self.qr_code = QrCodeAPI(client)
