from typing import TYPE_CHECKING

from .download_bill import DownloadBillAPI
from .download_fund_flow import DownloadFundFlowAPI
from .face import FaceAPI
from .mch import MchAPI
from .micro_pay import MicroPayAPI
from .mm_pay_mkt_transfers import MmPayMktTransfersAPI
from .order_query import OrderQueryAPI
from .pay_itil import PayItilAPI
from .refund_query import RefundQueryAPI
from .sec_api import SecApiAPI
from .tools import ToolsAPI

if TYPE_CHECKING:
    from ..client import PayV2Client


class PayResources:
    def _init_resources(self, client: "PayV2Client") -> None:
        self.mch = MchAPI(client)
        self.face = FaceAPI(client)
        self.mm_pay_mkt_transfers = MmPayMktTransfersAPI(client)
        self.mmpaymkttransfers = self.mm_pay_mkt_transfers
        self.download_bill = DownloadBillAPI(client)
        self.download_fund_flow = DownloadFundFlowAPI(client)
        self.micro_pay = MicroPayAPI(client)
        self.order_query = OrderQueryAPI(client)
        self.refund_query = RefundQueryAPI(client)
        self.pay_itil = PayItilAPI(client)
        self.sec_api = SecApiAPI(client)
        self.tools = ToolsAPI(client)
