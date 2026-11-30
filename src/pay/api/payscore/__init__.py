from wechat_sdk.pay._resource import PayResource

from .serviceorder import ServiceorderAPI


class PayscoreAPI(PayResource):
    def _init_children(self) -> None:
        self.serviceorder = ServiceorderAPI(self.client)
