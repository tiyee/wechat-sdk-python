from wechat_sdk.pay._resource import PayResource

from .coupons import CouponsAPI


class UsersAPI(PayResource):
    def _init_children(self) -> None:
        self.coupons = CouponsAPI(self.client)
