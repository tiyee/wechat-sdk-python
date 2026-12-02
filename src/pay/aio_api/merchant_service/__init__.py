# Generated from src/pay/api/merchant_service/__init__.py by tools/generate_aio_api.py.
from wechat_sdk.pay._resource import PayResource

from .complaint_notifications import ComplaintNotificationsAPI
from .complaints_v2 import ComplaintsV2API
from .images import ImagesAPI


class MerchantServiceAPI(PayResource):
    def _init_children(self) -> None:
        self.complaint_notifications = ComplaintNotificationsAPI(self.client)
        self.complaints_v2 = ComplaintsV2API(self.client)
        self.images = ImagesAPI(self.client)
