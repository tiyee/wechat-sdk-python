from wechat_sdk.pay._resource import PayResource

from .mch_transfer import MchTransferAPI


class FundAppAPI(PayResource):
    def _init_children(self) -> None:
        self.mch_transfer = MchTransferAPI(self.client)
