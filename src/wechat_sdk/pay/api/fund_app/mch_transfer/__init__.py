from wechat_sdk.pay._resource import PayResource

from .elecsign import ElecsignAPI
from .transfer_bills import TransferBillsAPI
from .user_confirm_authorization import UserConfirmAuthorizationAPI


class MchTransferAPI(PayResource):
    def _init_children(self) -> None:
        self.elecsign = ElecsignAPI(self.client)
        self.transfer_bills = TransferBillsAPI(self.client)
        self.user_confirm_authorization = UserConfirmAuthorizationAPI(self.client)
