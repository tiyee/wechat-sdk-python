from typing import TYPE_CHECKING

from .bill import BillAPI
from .businesscircle import BusinesscircleAPI
from .certificates import CertificatesAPI
from .combine_transactions import CombineTransactionsAPI
from .fund_app import FundAppAPI
from .marketing import MarketingAPI
from .med_ins import MedInsAPI
from .merchant_service import MerchantServiceAPI
from .offlineface import OfflinefaceAPI
from .offlinefacemch import OfflinefacemchAPI
from .payscore import PayscoreAPI
from .profitsharing import ProfitsharingAPI
from .refund import RefundAPI
from .security import SecurityAPI
from .smartguide import SmartguideAPI
from .transactions import TransactionsAPI
from .vehicle import VehicleAPI

if TYPE_CHECKING:
    from ..client import PayV3Client


class PayResources:
    def _init_resources(self, client: "PayV3Client") -> None:
        self.bill = BillAPI(client)
        self.businesscircle = BusinesscircleAPI(client)
        self.certificates = CertificatesAPI(client)
        self.combine_transactions = CombineTransactionsAPI(client)
        self.fund_app = FundAppAPI(client)
        self.marketing = MarketingAPI(client)
        self.med_ins = MedInsAPI(client)
        self.merchant_service = MerchantServiceAPI(client)
        self.offlineface = OfflinefaceAPI(client)
        self.offlinefacemch = OfflinefacemchAPI(client)
        self.payscore = PayscoreAPI(client)
        self.profitsharing = ProfitsharingAPI(client)
        self.refund = RefundAPI(client)
        self.security = SecurityAPI(client)
        self.smartguide = SmartguideAPI(client)
        self.transactions = TransactionsAPI(client)
        self.vehicle = VehicleAPI(client)
