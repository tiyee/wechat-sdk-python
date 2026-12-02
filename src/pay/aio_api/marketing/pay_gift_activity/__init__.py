# Generated from src/pay/api/marketing/pay_gift_activity/__init__.py by tools/generate_aio_api.py.
from wechat_sdk.pay._resource import PayResource

from .activities import ActivitiesAPI
from .unique_threshold_activity import UniqueThresholdActivityAPI


class PayGiftActivityAPI(PayResource):
    def _init_children(self) -> None:
        self.activities = ActivitiesAPI(self.client)
        self.unique_threshold_activity = UniqueThresholdActivityAPI(self.client)
