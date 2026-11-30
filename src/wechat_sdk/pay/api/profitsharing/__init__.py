from wechat_sdk.pay._resource import PayResource

from .bills import BillsAPI
from .orders import OrdersAPI
from .receivers import ReceiversAPI
from .return_orders import ReturnOrdersAPI
from .transactions import TransactionsAPI


class ProfitsharingAPI(PayResource):
    def _init_children(self) -> None:
        self.bills = BillsAPI(self.client)
        self.orders = OrdersAPI(self.client)
        self.receivers = ReceiversAPI(self.client)
        self.return_orders = ReturnOrdersAPI(self.client)
        self.transactions = TransactionsAPI(self.client)
