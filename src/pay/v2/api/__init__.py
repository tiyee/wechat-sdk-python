from typing import TYPE_CHECKING

from .downloadbill import DownloadBillAPI
from .downloadfundflow import DownloadFundFlowAPI
from .face import FaceAPI
from .mch import MchAPI
from .micropay import MicroPayAPI
from .mmpaymkttransfers import MmPayMktTransfersAPI
from .orderquery import OrderQueryAPI
from .payitil import PayItilAPI
from .refundquery import RefundQueryAPI
from .secapi import SecApiAPI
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
