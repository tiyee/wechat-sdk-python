# Generated from src/pay/api/offline_face/__init__.py by tools/generate_aio_api.py.
from wechat_sdk.pay._resource import PayResource

from .auth_info import AuthInfoAPI
from .contracts import ContractsAPI
from .face_collections import FaceCollectionsAPI
from .repayment_url import RepaymentUrlAPI
from .transactions import TransactionsAPI


class OfflineFaceAPI(PayResource):
    def _init_children(self) -> None:
        self.auth_info = AuthInfoAPI(self.client)
        self.contracts = ContractsAPI(self.client)
        self.face_collections = FaceCollectionsAPI(self.client)
        self.repayment_url = RepaymentUrlAPI(self.client)
        self.transactions = TransactionsAPI(self.client)
