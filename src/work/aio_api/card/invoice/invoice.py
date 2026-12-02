# Generated from src/work/api/card/invoice/invoice.py by tools/generate_aio_api.py.
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.aio_api.card.invoice.reimburse import ReimburseAPI


class InvoiceAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.reimburse = ReimburseAPI(client)
