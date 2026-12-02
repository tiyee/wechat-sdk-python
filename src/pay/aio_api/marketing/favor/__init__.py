# Generated from src/pay/api/marketing/favor/__init__.py by tools/generate_aio_api.py.
from wechat_sdk.pay._resource import PayResource

from .callbacks import CallbacksAPI
from .coupon_stocks import CouponStocksAPI
from .media import MediaAPI
from .stocks import StocksAPI
from .users import UsersAPI


class FavorAPI(PayResource):
    def _init_children(self) -> None:
        self.callbacks = CallbacksAPI(self.client)
        self.coupon_stocks = CouponStocksAPI(self.client)
        self.media = MediaAPI(self.client)
        self.stocks = StocksAPI(self.client)
        self.users = UsersAPI(self.client)
