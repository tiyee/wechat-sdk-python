from typing import TYPE_CHECKING

from .downloadbill import DownloadbillAPI
from .downloadfundflow import DownloadfundflowAPI
from .face import FaceAPI
from .mch import MchAPI
from .micropay import MicropayAPI
from .mmpaymkttransfers import MmpaymkttransfersAPI
from .orderquery import OrderqueryAPI
from .payitil import PayitilAPI
from .refundquery import RefundqueryAPI
from .secapi import SecapiAPI
from .tools import ToolsAPI

if TYPE_CHECKING:
    from ..client import PayV2Client


class PayResources:
    def _init_resources(self, client: "PayV2Client") -> None:
        self.mch = MchAPI(client)
        self.face = FaceAPI(client)
        self.mmpaymkttransfers = MmpaymkttransfersAPI(client)
        self.downloadbill = DownloadbillAPI(client)
        self.downloadfundflow = DownloadfundflowAPI(client)
        self.micropay = MicropayAPI(client)
        self.orderquery = OrderqueryAPI(client)
        self.refundquery = RefundqueryAPI(client)
        self.payitil = PayitilAPI(client)
        self.secapi = SecapiAPI(client)
        self.tools = ToolsAPI(client)
