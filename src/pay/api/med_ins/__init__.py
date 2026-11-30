from wechat_sdk.pay._resource import PayResource

from .orders import OrdersAPI
from .refunds import RefundsAPI


class MedInsAPI(PayResource):
    def _init_children(self) -> None:
        self.orders = OrdersAPI(self.client)
        self.refunds = RefundsAPI(self.client)
