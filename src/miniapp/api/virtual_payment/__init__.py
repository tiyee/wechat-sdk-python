"""小程序虚拟支付接口。"""

from .bills import BillsAPI
from .complaints import ComplaintsAPI
from .goods import GoodsAPI
from .orders import OrdersAPI
from .settlement import SettlementAPI
from .subscriptions import SubscriptionsAPI


class VirtualPaymentAPI(
    OrdersAPI, SubscriptionsAPI, GoodsAPI, SettlementAPI, BillsAPI, ComplaintsAPI
):
    """保持原调用入口，共用一个小程序客户端。"""
