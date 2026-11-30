from wechat_sdk.pay._resource import PayResource

from .authinfo import AuthinfoAPI
from .contracts import ContractsAPI
from .face_collections import FaceCollectionsAPI
from .repayment_url import RepaymentUrlAPI
from .transactions import TransactionsAPI


class OfflinefaceAPI(PayResource):
    def _init_children(self) -> None:
        self.authinfo = AuthinfoAPI(self.client)
        self.contracts = ContractsAPI(self.client)
        self.face_collections = FaceCollectionsAPI(self.client)
        self.repayment_url = RepaymentUrlAPI(self.client)
        self.transactions = TransactionsAPI(self.client)
