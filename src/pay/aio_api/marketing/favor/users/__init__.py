# Generated from src/pay/api/marketing/favor/users/__init__.py by tools/generate_aio_api.py.
from wechat_sdk.pay._resource import PayResource

from .coupons import CouponsAPI


class UsersAPI(PayResource):
    def _init_children(self) -> None:
        self.coupons = CouponsAPI(self.client)
