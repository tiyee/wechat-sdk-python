# Generated from src/pay/api/partner/transactions/__init__.py by tools/generate_aio_api.py.
from .app import AppAPI
from .h5 import H5API
from .jsapi import JsapiAPI
from .native import NativeAPI
from .order import OrderAPI


class PartnerTransactionsAPI(OrderAPI):
    def _init_children(self) -> None:
        self.app = AppAPI(self.client)
        self.h5 = H5API(self.client)
        self.jsapi = JsapiAPI(self.client)
        self.native = NativeAPI(self.client)
        self.order = OrderAPI(self.client)
