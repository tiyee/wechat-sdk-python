# Generated from src/pay/api/pay_score/__init__.py by tools/generate_aio_api.py.
from wechat_sdk.pay._resource import PayResource

from .service_order import ServiceOrderAPI


class PayScoreAPI(PayResource):
    def _init_children(self) -> None:
        self.service_order = ServiceOrderAPI(self.client)
