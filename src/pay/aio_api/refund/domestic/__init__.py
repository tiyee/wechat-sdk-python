# Generated from src/pay/api/refund/domestic/__init__.py by tools/generate_aio_api.py.
from wechat_sdk.pay._resource import PayResource

from .refunds import RefundsAPI


class DomesticAPI(PayResource):
    def _init_children(self) -> None:
        self.refunds = RefundsAPI(self.client)
