# Generated from src/pay/api/refund/__init__.py by tools/generate_aio_api.py.
from wechat_sdk.pay._resource import PayResource

from .domestic import DomesticAPI


class RefundAPI(PayResource):
    def _init_children(self) -> None:
        self.domestic = DomesticAPI(self.client)
