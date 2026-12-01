from typing import TYPE_CHECKING

from .bill import BillAPI
from .business_circle import BusinessCircleAPI
from .certificates import CertificatesAPI
from .combine_transactions import CombineTransactionsAPI
from .fund_app import FundAppAPI
from .marketing import MarketingAPI
from .med_ins import MedInsAPI
from .merchant_service import MerchantServiceAPI
from .offline_face import OfflineFaceAPI
from .offline_face_mch import OfflineFaceMchAPI
from .partner_transactions import PartnerTransactionsAPI
from .pay_score import PayScoreAPI
from .profit_sharing import ProfitSharingAPI
from .refund import RefundAPI
from .security import SecurityAPI
from .smart_guide import SmartGuideAPI
from .transactions import TransactionsAPI
from .vehicle import VehicleAPI

if TYPE_CHECKING:
    from ..client import PayV3Client


class PayResources:
    def _init_resources(self, client: "PayV3Client") -> None:
        self.bill = BillAPI(client)
        self.business_circle = BusinessCircleAPI(client)
        self.certificates = CertificatesAPI(client)
        self.combine_transactions = CombineTransactionsAPI(client)
        self.fund_app = FundAppAPI(client)
        self.marketing = MarketingAPI(client)
        self.med_ins = MedInsAPI(client)
        self.merchant_service = MerchantServiceAPI(client)
        self.offline_face = OfflineFaceAPI(client)
        self.offline_face_mch = OfflineFaceMchAPI(client)
        self.partner_transactions = PartnerTransactionsAPI(client)
        self.pay_score = PayScoreAPI(client)
        self.profit_sharing = ProfitSharingAPI(client)
        self.refund = RefundAPI(client)
        self.security = SecurityAPI(client)
        self.smart_guide = SmartGuideAPI(client)
        self.transactions = TransactionsAPI(client)
        self.vehicle = VehicleAPI(client)
