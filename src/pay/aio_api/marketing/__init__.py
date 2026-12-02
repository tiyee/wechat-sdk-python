# Generated from src/pay/api/marketing/__init__.py by tools/generate_aio_api.py.
from wechat_sdk.pay._resource import PayResource

from .favor import FavorAPI
from .partnerships import PartnershipsAPI
from .pay_gift_activity import PayGiftActivityAPI


class MarketingAPI(PayResource):
    def _init_children(self) -> None:
        self.favor = FavorAPI(self.client)
        self.partnerships = PartnershipsAPI(self.client)
        self.pay_gift_activity = PayGiftActivityAPI(self.client)
