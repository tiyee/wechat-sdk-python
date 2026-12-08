from ... import WorkAPI
from .reimburse import ReimburseAPI


class InvoiceAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.reimburse = ReimburseAPI(client)
