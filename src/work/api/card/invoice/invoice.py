from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.api.card.invoice.reimburse import ReimburseAPI


class InvoiceAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.reimburse = ReimburseAPI(client)
