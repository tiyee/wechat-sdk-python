# Generated from src/pay/api/fund_app/mch_transfer/__init__.py by tools/generate_aio_api.py.
from wechat_sdk.pay._resource import PayResource

from .elec_sign import ElecSignAPI
from .transfer_bills import TransferBillsAPI
from .user_confirm_authorization import UserConfirmAuthorizationAPI


class MchTransferAPI(PayResource):
    def _init_children(self) -> None:
        self.elec_sign = ElecSignAPI(self.client)
        self.transfer_bills = TransferBillsAPI(self.client)
        self.user_confirm_authorization = UserConfirmAuthorizationAPI(self.client)
