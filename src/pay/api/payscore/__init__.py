from wechat_sdk.pay._resource import PayResource

from .serviceorder import ServiceOrderAPI


class PayScoreAPI(PayResource):
    def _init_children(self) -> None:
        self.service_order = ServiceOrderAPI(self.client)
